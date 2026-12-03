-- The two queues and the statuses of slice 1 (docs/slice-1-contract.md).
-- Each table has the name of its object on the architecture board: db/incoming, db/outgoing, db/statuses.

-- Every message that came in, under the id that Meta gave it. A notification that arrives twice finds the first one.
create table incoming (
    id bigint generated always as identity primary key,
    meta_message_id text not null unique,
    phone_number_id text not null,
    from_user_id text,
    from_wa_id text,
    profile_name text,
    type text not null,
    body text,
    sent_at timestamptz,
    received_at timestamptz not null,
    handled_at timestamptz
);
create index incoming_waiting on incoming (id) where handled_at is null;

-- The answers. One for each message that came in, written in the same transaction that marks the message as handled.
create table outgoing (
    id bigint generated always as identity primary key,
    incoming_id bigint not null unique references incoming (id),
    phone_number_id text not null,
    to_wa_id text,
    to_user_id text,
    body text not null,
    kind text not null,
    sources jsonb,
    state text not null,
    attempts integer not null default 0,
    next_try_at timestamptz,
    meta_message_id text,
    error text,
    created_at timestamptz not null,
    sent_at timestamptz
);
create index outgoing_ready on outgoing (id) where state = 'ready';

-- The id of every answer that Meta took, and each status that Meta reports for it afterwards.
create table statuses (
    id bigint generated always as identity primary key,
    meta_message_id text not null,
    status text not null,
    at timestamptz,
    received_at timestamptz not null,
    unique (meta_message_id, status)
);
