-- Leads
create table if not exists public.leads (
  id bigserial primary key,
  user_id bigint,
  username text,
  first_name text,
  phone text,
  email text,
  note text,
  status text default 'new',
  created_at timestamptz default now()
);

-- Catalog
create table if not exists public.catalog (
  id bigserial primary key,
  title text,
  price numeric,
  stock int,
  created_at timestamptz default now()
);

-- Optional raw JSON mirrors
create table if not exists public.users_json (
  id bigserial primary key,
  payload jsonb,
  created_at timestamptz default now()
);

create table if not exists public.stats_json (
  id bigserial primary key,
  payload jsonb,
  created_at timestamptz default now()
);
