/* Sends every form marked data-table="..." to the database through assets/data.js.
   Named fields that match a table column are saved in that column; any other
   named field is kept together in the "data" column (enquiries and applications). */
(() => {
const COLS = {
  enquiries: ["kind", "name", "email", "phone", "subject", "message", "company"],
  applications: ["job_id", "job_title", "division", "name", "email", "phone", "location", "visa_status", "message"],
  vacancies: ["company", "contact_name", "email", "phone", "role", "division", "location", "positions", "work_type", "salary", "sponsorship", "details"],
  subscribers: ["name", "email", "divisions", "locations"]
};
const MAX = 5 * 1024 * 1024, OK_EXT = /\.(pdf|docx?|rtf)$/i;
const DONE = {
  enquiries: "Thank you. Your message has been sent and our team will be in touch soon.",
  applications: "Thank you. Your application has been received. A consultant will contact you if your experience matches.",
  vacancies: "Thank you. Your vacancy has been sent. A consultant will call you within one business day.",
  subscribers: "You're subscribed. We'll email you when matching jobs are listed."
};

document.addEventListener("submit", async e => {
  const f = e.target.closest("form[data-table]");
  if (!f) return;
  e.preventDefault();
  const table = f.dataset.table, st = f.querySelector(".fstatus"), btn = f.querySelector("button[type=submit]");
  const say = (msg, ok) => { if (st) { st.textContent = msg; st.className = "fstatus " + (ok ? "ok" : "err"); } };
  if (!f.reportValidity()) return;
  const row = {}, extra = {};
  let file = null;
  const fd = new FormData(f);
  for (const [k, v] of fd.entries()) {
    if (k.startsWith("_")) continue;
    if (v instanceof File) { if (v.size) file = v; continue; }
    const val = typeof v === "string" ? v.trim() : v;
    const multi = f.querySelectorAll(`[name="${k}"][type=checkbox]`).length > 0;
    const target = COLS[table].includes(k) ? row : extra;
    if (multi) (target[k] = target[k] || []).push(val);
    else if (val !== "") target[k] = val;
  }
  if (file) {
    if (file.size > MAX) return say("Your resume is larger than 5 MB. Please attach a smaller file.", false);
    if (!OK_EXT.test(file.name)) return say("Please attach your resume as a PDF or Word document.", false);
  }
  if (table === "enquiries") row.kind = f.dataset.kind || "contact";
  if (row.positions) row.positions = parseInt(row.positions, 10) || 1;
  if (Object.keys(extra).length && (table === "enquiries" || table === "applications")) row.data = extra;
  row.source_page = location.pathname.split("/").pop() || "index.html";
  btn.disabled = true; const label = btn.textContent; btn.textContent = "Sending…";
  try {
    const r = await AWR.submit(table, row, file);
    f.reset();
    f.querySelectorAll("input[type=hidden][data-keep]").forEach(i => i.value = i.dataset.keep);
    say(r.duplicate ? "You're already subscribed. Thank you." : DONE[table] + (r.demo ? " (Demo mode: saved in this browser only until the database is connected.)" : ""), true);
  } catch (err) {
    say(err.message || "Sorry, something went wrong. Please try again.", false);
  } finally { btn.disabled = false; btn.textContent = label; }
});
})();
