#!/usr/bin/env python3
"""Tries tools/board_code.py: a board and a code that agree, and each way in which they can disagree."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import board_code  # noqa: E402


class BoardAgainstCode(unittest.TestCase):

    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        root = Path(self.folder.name)
        board_code.ROOT = root
        board_code.MODEL = root / "docs/architecture-board/system.json"
        board_code.PACKAGES = root / "src/main/java/com/adlanda/chatbot"
        board_code.MIGRATIONS = root / "src/main/resources/db/migration"
        board_code.MODEL.parent.mkdir(parents=True)
        (board_code.PACKAGES / "webhook").mkdir(parents=True)
        (board_code.PACKAGES / "webhook" / "Webhook.java").write_text("class Webhook {}", encoding="utf-8")
        board_code.MIGRATIONS.mkdir(parents=True)
        (board_code.MIGRATIONS / "V1__first.sql").write_text("create table incoming (id bigint);\n", encoding="utf-8")
        self.nodes = [
            {"id": "webhook", "type": "service", "state": "implemented"},
            {"id": "handler", "type": "service", "state": "designed"},
            {"id": "db/incoming", "type": "table", "state": "implemented"},
            {"id": "db/outgoing", "type": "table", "state": "designed"},
            {"id": "cloud-api", "type": "external", "state": "implemented"},
        ]

    def tearDown(self):
        self.folder.cleanup()

    def problems(self):
        board_code.MODEL.write_text(json.dumps({"nodes": self.nodes}), encoding="utf-8")
        return board_code.problems()[0]

    def test_a_board_and_a_code_that_agree(self):
        self.assertEqual(self.problems(), [])

    def test_a_part_that_is_implemented_and_has_no_code(self):
        self.nodes[1]["state"] = "implemented"
        self.assertIn("the object handler is implemented, and the code has no package", self.problems()[0])

    def test_a_part_that_has_code_and_is_still_designed(self):
        self.nodes[0]["state"] = "designed"
        self.assertIn("the object webhook is still designed", self.problems()[0])

    def test_a_table_that_is_implemented_and_no_migration_creates(self):
        self.nodes[3]["state"] = "implemented"
        self.assertIn("no migration creates the table outgoing", self.problems()[0])

    def test_a_table_that_a_migration_creates_and_is_still_designed(self):
        self.nodes[2]["state"] = "designed"
        self.assertIn("the object db/incoming is still designed", self.problems()[0])

    def test_a_package_that_the_board_does_not_know(self):
        (board_code.PACKAGES / "other").mkdir()
        (board_code.PACKAGES / "other" / "Other.java").write_text("class Other {}", encoding="utf-8")
        self.assertIn("the board has no part of the service with the id other", self.problems()[0])

    def test_a_table_that_the_board_does_not_know(self):
        (board_code.MIGRATIONS / "V2__second.sql").write_text("CREATE TABLE IF NOT EXISTS other (id bigint);\n", encoding="utf-8")
        self.assertIn("the board has no object db/other", self.problems()[0])


if __name__ == "__main__":
    unittest.main()
