-- Aussie Worldwide Recruitment: database setup for Supabase.
-- Creates the tables used by the website and admin portal, the security rules,
-- and a private storage bucket for resumes. Safe to run more than once.
--
-- Security model:
--   * Visitors (anon) can ADD applications, vacancies, enquiries and job alert
--     sign-ups, but can never read them back.
--   * Visitors can read only PUBLISHED jobs and news articles.
--   * Only users listed in public.admins can read and manage everything.

create extension if not exists pgcrypto;

create table if not exists public.admins (
  user_id uuid primary key references auth.users(id) on delete cascade,
  created_at timestamptz not null default now()
);

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;
revoke all on function public.is_admin() from public;
grant execute on function public.is_admin() to anon, authenticated;

create table if not exists public.jobs (
  id uuid primary key default gen_random_uuid(),
  ref text, title text not null, division text, location text, country text default 'Australia',
  work_type text, salary text, visa_sponsorship boolean not null default false,
  summary text, description text,
  status text not null default 'draft' check (status in ('draft','published','closed')),
  created_at timestamptz not null default now(), updated_at timestamptz not null default now()
);

create table if not exists public.applications (
  id uuid primary key default gen_random_uuid(),
  job_id uuid references public.jobs(id) on delete set null, job_title text, division text,
  name text not null, email text not null, phone text, location text, visa_status text, message text,
  resume_path text, resume_name text, data jsonb, source_page text,
  status text not null default 'new', admin_notes text,
  created_at timestamptz not null default now()
);

create table if not exists public.vacancies (
  id uuid primary key default gen_random_uuid(),
  company text not null, contact_name text not null, email text not null, phone text,
  role text not null, division text, location text, positions int default 1, work_type text, salary text,
  sponsorship text, details text, source_page text,
  status text not null default 'new', admin_notes text,
  created_at timestamptz not null default now()
);

create table if not exists public.enquiries (
  id uuid primary key default gen_random_uuid(),
  kind text not null default 'contact', name text, email text not null, phone text, company text,
  subject text, message text, data jsonb, source_page text,
  status text not null default 'new', admin_notes text,
  created_at timestamptz not null default now()
);

create table if not exists public.subscribers (
  id uuid primary key default gen_random_uuid(),
  email text not null, name text, divisions text[], locations text[], source_page text,
  created_at timestamptz not null default now()
);
create unique index if not exists subscribers_email_key on public.subscribers (lower(email));

create table if not exists public.posts (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique, title text not null, category text, excerpt text, body text, image_url text,
  status text not null default 'draft' check (status in ('draft','published')),
  published_at timestamptz default now(), created_at timestamptz not null default now()
);

-- Basic size limits so the public forms can't be abused with huge submissions.
do $$ begin
  alter table public.applications add constraint applications_sizes check (length(coalesce(message,'')) <= 5000 and length(name) <= 200 and length(email) <= 254);
exception when duplicate_object then null; end $$;
do $$ begin
  alter table public.vacancies add constraint vacancies_sizes check (length(coalesce(details,'')) <= 8000 and length(company) <= 200 and length(email) <= 254);
exception when duplicate_object then null; end $$;
do $$ begin
  alter table public.enquiries add constraint enquiries_sizes check (length(coalesce(message,'')) <= 8000 and length(email) <= 254 and kind in ('contact','chat','visa_assessment','executive_search','consultation'));
exception when duplicate_object then null; end $$;

create index if not exists jobs_status_created on public.jobs (status, created_at desc);
create index if not exists applications_job on public.applications (job_id);
create index if not exists posts_status_pub on public.posts (status, published_at desc);

-- Row level security
alter table public.admins enable row level security;
alter table public.jobs enable row level security;
alter table public.applications enable row level security;
alter table public.vacancies enable row level security;
alter table public.enquiries enable row level security;
alter table public.subscribers enable row level security;
alter table public.posts enable row level security;

drop policy if exists "admins read own" on public.admins;
create policy "admins read own" on public.admins for select to authenticated using (user_id = auth.uid());

drop policy if exists "public reads published jobs" on public.jobs;
create policy "public reads published jobs" on public.jobs for select to anon, authenticated using (status = 'published' or public.is_admin());
drop policy if exists "admins manage jobs" on public.jobs;
create policy "admins manage jobs" on public.jobs for all to authenticated using (public.is_admin()) with check (public.is_admin());

drop policy if exists "public reads published posts" on public.posts;
create policy "public reads published posts" on public.posts for select to anon, authenticated using (status = 'published' or public.is_admin());
drop policy if exists "admins manage posts" on public.posts;
create policy "admins manage posts" on public.posts for all to authenticated using (public.is_admin()) with check (public.is_admin());

do $$ declare t text; begin
  foreach t in array array['applications','vacancies','enquiries','subscribers'] loop
    execute format('drop policy if exists "public can submit" on public.%I', t);
    execute format('create policy "public can submit" on public.%I for insert to anon, authenticated with check (true)', t);
    execute format('drop policy if exists "admins manage" on public.%I', t);
    execute format('create policy "admins manage" on public.%I for all to authenticated using (public.is_admin()) with check (public.is_admin())', t);
  end loop;
end $$;

-- Visitors may only set the fields a form sends; status and notes always start fresh.
create or replace function public.reset_admin_fields() returns trigger language plpgsql as $$
begin
  if not public.is_admin() then
    if tg_table_name <> 'subscribers' then new.status := 'new'; new.admin_notes := null; end if;
    new.created_at := now();
  end if;
  return new;
end $$;
do $$ declare t text; begin
  foreach t in array array['applications','vacancies','enquiries','subscribers'] loop
    execute format('drop trigger if exists reset_admin_fields on public.%I', t);
    execute format('create trigger reset_admin_fields before insert on public.%I for each row execute function public.reset_admin_fields()', t);
  end loop;
end $$;

create or replace function public.touch_updated_at() returns trigger language plpgsql as $$
begin new.updated_at := now(); return new; end $$;
drop trigger if exists jobs_touch on public.jobs;
create trigger jobs_touch before update on public.jobs for each row execute function public.touch_updated_at();

-- Table privileges for the API roles
grant usage on schema public to anon, authenticated;
grant select on public.jobs, public.posts to anon;
grant insert on public.applications, public.vacancies, public.enquiries, public.subscribers to anon;
grant select, insert, update, delete on public.jobs, public.posts, public.applications, public.vacancies, public.enquiries, public.subscribers to authenticated;
grant select on public.admins to authenticated;

-- Private resume storage: visitors can upload, only admins can open files.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('resumes', 'resumes', false, 5242880, array['application/pdf','application/msword','application/vnd.openxmlformats-officedocument.wordprocessingml.document','application/rtf','text/rtf','application/octet-stream'])
on conflict (id) do update set public = false, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;

drop policy if exists "public uploads resumes" on storage.objects;
create policy "public uploads resumes" on storage.objects for insert to anon, authenticated with check (bucket_id = 'resumes');
drop policy if exists "admins read resumes" on storage.objects;
create policy "admins read resumes" on storage.objects for select to authenticated using (bucket_id = 'resumes' and public.is_admin());
drop policy if exists "admins delete resumes" on storage.objects;
create policy "admins delete resumes" on storage.objects for delete to authenticated using (bucket_id = 'resumes' and public.is_admin());

-- To make someone an administrator: create their user in Authentication > Users,
-- then run:  insert into public.admins (user_id) select id from auth.users where email = 'their@email.com';
