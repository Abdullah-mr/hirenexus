/* Data layer shared by the public site and the admin portal.
   Live mode: when assets/config.js has Supabase details, everything is read from
   and saved to the Supabase database (tables awr_jobs, awr_applications, awr_vacancies,
   awr_enquiries, awr_subscribers, awr_posts; private storage bucket awr-resumes).
   Demo mode: without those details, sample jobs and news come from assets/seed.js and
   form submissions are kept in this browser only, so the site can be tried safely. */
(() => {
const C = window.AWR_CONFIG || {};
const LIVE = !!(C.supabaseUrl && C.supabaseKey);
let sbPromise = null;
function sb() {
  if (!LIVE) return Promise.resolve(null);
  if (!sbPromise) sbPromise = new Promise((res, rej) => {
    if (window.supabase && window.supabase.createClient) return res(window.supabase.createClient(C.supabaseUrl, C.supabaseKey));
    const s = document.createElement("script");
    s.src = "assets/vendor/supabase-2.119.2.js";
    s.onload = () => res(window.supabase.createClient(C.supabaseUrl, C.supabaseKey));
    s.onerror = () => rej(new Error("Could not load the database library"));
    document.head.appendChild(s);
  });
  return sbPromise;
}

/* ---------- demo storage (this browser only) ---------- */
const KEY = t => "awr_demo_" + t;
const uid = () => (crypto.randomUUID ? crypto.randomUUID() : String(Date.now()) + Math.random().toString(16).slice(2));
function dget(t) {
  try { const v = JSON.parse(localStorage.getItem(KEY(t)) || "null"); if (v) return v; } catch (e) {}
  const seed = (window.AWR_SEED && window.AWR_SEED[t]) || [];
  return seed.map(r => ({ ...r }));
}
function dset(t, rows) { try { localStorage.setItem(KEY(t), JSON.stringify(rows)); } catch (e) {} }

const PUBLIC_TABLES = ["applications", "vacancies", "enquiries", "subscribers"];
/* Database names carry an "awr_" prefix so the site can share a Supabase project safely. */
const PREFIX = C.tablePrefix == null ? "awr_" : C.tablePrefix;
const T = t => PREFIX + t;
const BUCKET = C.resumeBucket || "awr-resumes";
const IS_ADMIN = PREFIX + "is_admin";

const AWR = {
  live: LIVE,
  config: C,

  /* Save a public form. file (optional) is a resume File, stored privately. */
  async submit(table, row, file) {
    if (!PUBLIC_TABLES.includes(table)) throw new Error("Unknown form");
    row = { ...row };
    if (!LIVE) {
      if (file) row.resume_name = file.name;
      const rows = dget(table);
      if (table === "subscribers" && rows.some(r => r.email.toLowerCase() === row.email.toLowerCase())) return { ok: true, duplicate: true };
      rows.unshift({ id: uid(), status: "new", created_at: new Date().toISOString(), ...row });
      dset(table, rows);
      return { ok: true, demo: true };
    }
    const db = await sb();
    if (file) {
      const safe = file.name.replace(/[^\w.\-]+/g, "_").slice(-80);
      const path = new Date().toISOString().slice(0, 10) + "/" + uid() + "-" + safe;
      const up = await db.storage.from(BUCKET).upload(path, file, { contentType: file.type || "application/octet-stream", upsert: false });
      if (up.error) throw new Error("The resume could not be uploaded. Please try again, or email it to us.");
      row.resume_path = path; row.resume_name = file.name;
    }
    const { error } = await db.from(T(table)).insert(row);
    if (error) {
      if (table === "subscribers" && error.code === "23505") return { ok: true, duplicate: true };
      throw new Error("Sorry, that didn't go through. Please try again, or contact us by phone or email.");
    }
    return { ok: true };
  },

  /* Published jobs, newest first. f: {q, division, country, visa, type} */
  async jobs(f = {}) {
    let rows;
    if (!LIVE) rows = dget("jobs").filter(j => j.status === "published");
    else {
      const db = await sb();
      const { data, error } = await db.from(T("jobs")).select("*").eq("status", "published").order("created_at", { ascending: false }).limit(500);
      if (error) throw error; rows = data;
    }
    const q = (f.q || "").trim().toLowerCase();
    return rows.filter(j =>
      (!q || [j.title, j.summary, j.location, j.division].join(" ").toLowerCase().includes(q)) &&
      (!f.division || j.division === f.division) &&
      (!f.country || j.country === f.country) &&
      (!f.type || j.work_type === f.type) &&
      (!f.visa || j.visa_sponsorship)
    ).sort((a, b) => (b.created_at || "").localeCompare(a.created_at || ""));
  },
  async job(id) {
    if (!LIVE) return dget("jobs").find(j => String(j.id) === String(id) && j.status === "published") || null;
    const db = await sb();
    const { data } = await db.from(T("jobs")).select("*").eq("id", id).eq("status", "published").maybeSingle();
    return data;
  },
  async posts() {
    if (!LIVE) return dget("posts").filter(p => p.status === "published").sort((a, b) => (b.published_at || "").localeCompare(a.published_at || ""));
    const db = await sb();
    const { data, error } = await db.from(T("posts")).select("id,slug,title,category,excerpt,image_url,published_at").eq("status", "published").order("published_at", { ascending: false });
    if (error) throw error; return data;
  },
  async post(slug) {
    if (!LIVE) return dget("posts").find(p => p.slug === slug && p.status === "published") || null;
    const db = await sb();
    const { data } = await db.from(T("posts")).select("*").eq("slug", slug).eq("status", "published").maybeSingle();
    return data;
  },

  /* ---------- admin portal ---------- */
  admin: {
    async signIn(email, password) {
      if (!LIVE) { sessionStorage.setItem("awr_demo_admin", email || "demo"); return { email: email || "demo" }; }
      const db = await sb();
      const { data, error } = await db.auth.signInWithPassword({ email, password });
      if (error) throw new Error("Email or password is incorrect.");
      const ok = await db.rpc(IS_ADMIN);
      if (!ok.data) { await db.auth.signOut(); throw new Error("This account is not set up as an administrator."); }
      return data.user;
    },
    async user() {
      if (!LIVE) { const e = sessionStorage.getItem("awr_demo_admin"); return e ? { email: e } : null; }
      const db = await sb();
      const { data } = await db.auth.getUser();
      if (!data.user) return null;
      const ok = await db.rpc(IS_ADMIN);
      return ok.data ? data.user : null;
    },
    async signOut() { if (!LIVE) return sessionStorage.removeItem("awr_demo_admin"); const db = await sb(); await db.auth.signOut(); },
    async resetPassword(email) {
      if (!LIVE) return;
      const db = await sb();
      await db.auth.resetPasswordForEmail(email, { redirectTo: location.href.split("#")[0] });
    },
    async updatePassword(pw) { const db = await sb(); const { error } = await db.auth.updateUser({ password: pw }); if (error) throw error; },
    async list(table) {
      if (!LIVE) return dget(table).sort((a, b) => ((b.created_at || b.published_at || "")).localeCompare(a.created_at || a.published_at || ""));
      const db = await sb();
      const order = table === "posts" ? "published_at" : "created_at";
      const { data, error } = await db.from(T(table)).select("*").order(order, { ascending: false, nullsFirst: true }).limit(1000);
      if (error) throw error; return data;
    },
    async save(table, row) {
      if (!LIVE) {
        const rows = dget(table);
        if (row.id) { const i = rows.findIndex(r => String(r.id) === String(row.id)); if (i >= 0) rows[i] = { ...rows[i], ...row }; }
        else rows.unshift({ ...row, id: uid(), created_at: new Date().toISOString() });
        dset(table, rows); return;
      }
      const db = await sb();
      const { id, created_at, ...rest } = row;
      const r = id ? await db.from(T(table)).update(rest).eq("id", id) : await db.from(T(table)).insert(rest);
      if (r.error) throw new Error(r.error.message);
    },
    async remove(table, id) {
      if (!LIVE) { dset(table, dget(table).filter(r => String(r.id) !== String(id))); return; }
      const db = await sb();
      let path = null;
      if (table === "applications") { const { data } = await db.from(T(table)).select("resume_path").eq("id", id).maybeSingle(); path = data && data.resume_path; }
      const { error } = await db.from(T(table)).delete().eq("id", id);
      if (error) throw new Error(error.message);
      if (path) await db.storage.from(BUCKET).remove([path]); // also delete the uploaded resume file
    },
    async resumeUrl(path) {
      if (!LIVE || !path) return null;
      const db = await sb();
      const { data } = await db.storage.from(BUCKET).createSignedUrl(path, 300);
      return data && data.signedUrl;
    },
    resetDemo() { ["jobs", "posts", ...PUBLIC_TABLES].forEach(t => { try { localStorage.removeItem(KEY(t)); } catch (e) {} }); }
  },

  /* helpers for pages */
  esc(s) { return String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); },
  date(d) { try { return new Date(d).toLocaleDateString("en-AU", { day: "numeric", month: "short", year: "numeric" }); } catch (e) { return ""; } }
};
window.AWR = AWR;
})();
