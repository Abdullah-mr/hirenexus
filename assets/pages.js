/* Dynamic parts of the site: job search, job details, news list and articles. */
(() => {
const A = window.AWR, esc = A.esc, $ = id => document.getElementById(id);
const DIV = { migration: "Migration", engineering: "Engineering", automotive: "Automotive", scientific: "Scientific", agriculture: "Agriculture",
  trades: "Trades and labour", healthcare: "Health", care: "Care and disability", hospitality: "Hospitality", mining: "Mining", it: "IT", other: "Other" };
window.AWR_DIVNAMES = DIV;
const params = new URLSearchParams(location.search);

/* Plain text to HTML: blank lines split blocks, "- " lines become bullets,
   a short first line followed by more text becomes a heading. */
function rich(text) {
  return String(text || "").split(/\n\s*\n/).map(block => {
    const lines = block.split("\n").map(l => l.trim()).filter(Boolean);
    let out = "";
    if (lines.length > 1 && !lines[0].startsWith("- ") && lines[0].length < 70 && !/[.!?:]$/.test(lines[0])) out += "<h2>" + esc(lines.shift()) + "</h2>";
    let list = [];
    const flush = () => { if (list.length) { out += "<ul>" + list.map(l => "<li>" + esc(l) + "</li>").join("") + "</ul>"; list = []; } };
    lines.forEach(l => { if (l.startsWith("- ")) list.push(l.slice(2)); else { flush(); out += "<p>" + esc(l) + "</p>"; } });
    flush();
    return out;
  }).join("");
}
A.rich = rich;
const demo = (el, one) => { if (el && !A.live) el.innerHTML = '<p class="notice" style="margin-bottom:18px"><b>' + (one ? "Sample listing." : "Sample listings.") + '</b> ' + (one ? "This job demonstrates" : "These jobs demonstrate") + ' the website. Real vacancies will appear here once the client adds them in the admin portal.</p>'; };
const jobCard = j => `<a class="jrow" href="job.html?id=${encodeURIComponent(j.id)}"><h3>${esc(j.title)}</h3><span class="pay">${esc(j.salary || "")}</span>
<span class="meta"><span>${esc(j.location)}</span><span>${esc(j.work_type || "")}</span><span class="tag">${esc(DIV[j.division] || j.division || "")}</span>${j.visa_sponsorship ? '<span class="tag s">Visa sponsorship</span>' : ""}${j.country && j.country !== "Australia" ? '<span class="tag eu">' + esc(j.country) + "</span>" : ""}</span>
${j.summary ? `<p>${esc(j.summary)}</p>` : ""}</a>`;
A.jobCard = jobCard;

/* ---------- job search ---------- */
const jf = $("jobFilters");
if (jf) {
  demo($("demoNote"));
  ["q", "division", "country", "type"].forEach(k => { if (params.get(k)) jf.elements[k].value = params.get(k); });
  if (params.get("visa")) jf.elements.visa.checked = true;
  const run = async () => {
    const f = { q: jf.elements.q.value, division: jf.elements.division.value, country: jf.elements.country.value, type: jf.elements.type.value, visa: jf.elements.visa.checked };
    if (f.country === "Other") f.country = "";
    const qs = new URLSearchParams(); Object.entries(f).forEach(([k, v]) => { if (v) qs.set(k, v === true ? "1" : v); });
    history.replaceState(null, "", "jobs.html" + (qs.toString() ? "?" + qs : ""));
    try {
      const rows = await A.jobs(f);
      $("jobCount").textContent = rows.length + (rows.length === 1 ? " job" : " jobs") + " found";
      $("jobList").innerHTML = rows.length ? rows.map(jobCard).join("") : '<div class="empty"><h3>No jobs match your search</h3><p style="margin-top:8px">Try fewer filters, <a href="submit-resume.html" style="color:var(--cobalt)">send us your resume</a>, or <a href="job-alerts.html" style="color:var(--cobalt)">set up a job alert</a>.</p></div>';
    } catch (e) { $("jobCount").textContent = "Jobs couldn't be loaded. Please refresh the page."; }
  };
  let t; jf.addEventListener("input", () => { clearTimeout(t); t = setTimeout(run, 200); });
  jf.addEventListener("submit", e => { e.preventDefault(); run(); });
  run();
}

/* ---------- latest jobs on division pages ---------- */
/* Any .jlist can filter with data-division, data-q (text such as a city), data-country, data-visa and data-limit. */
document.querySelectorAll(".jlist").forEach(el => {
  const d = el.dataset;
  A.jobs({ division: d.division || "", q: d.q || "", country: d.country || "", visa: !!d.visa }).then(rows => {
    el.innerHTML = rows.slice(0, +(d.limit || 4)).map(jobCard).join("") || '<div class="empty">No current openings here right now. <a href="submit-resume.html" style="color:var(--cobalt)">Send us your resume</a> and we\'ll be in touch when one comes up.</div>';
  }).catch(() => { el.innerHTML = ""; });
});

/* ---------- job details ---------- */
if ($("jobBody")) {
  demo($("demoNote"), true);
  A.job(params.get("id")).then(j => {
    if (!j) {
      $("jobTitle").textContent = "This job is no longer available";
      $("jobLead").textContent = "It may have been filled or closed.";
      $("jobBody").innerHTML = '<p><a class="btn pri" href="jobs.html">Search current jobs</a></p>';
      $("apply").hidden = true; $("jobFacts").hidden = true; return;
    }
    document.title = j.title + " | Aussie Worldwide Recruitment";
    $("jobCrumb").textContent = $("jobTitle").textContent = j.title;
    $("jobLead").textContent = [j.location, j.salary].filter(Boolean).join(" · ");
    $("jobBody").innerHTML = rich(j.description || j.summary);
    const fact = (k, v) => v ? `<div><span>${k}</span><b>${esc(v)}</b></div>` : "";
    $("jobFacts").innerHTML = fact("Location", j.location) + fact("Country", j.country) + fact("Industry", DIV[j.division] || j.division) + fact("Type", j.work_type) + fact("Salary", j.salary) + fact("Visa sponsorship", j.visa_sponsorship ? "Available" : "Not offered") + fact("Reference", j.ref) + fact("Listed", A.date(j.created_at));
    const f = document.querySelector("#apply form");
    [["job_id", j.id], ["job_title", j.title], ["division", j.division]].forEach(([k, v]) => { const i = f.elements[k]; i.value = v; i.dataset.keep = v; });
  });
}

/* ---------- news ---------- */
if ($("postList")) {
  let all = [];
  const show = c => { const rows = all.filter(p => !c || p.category === c);
    $("postList").innerHTML = rows.length ? rows.map(p => `<a class="pcard" href="post.html?slug=${encodeURIComponent(p.slug)}"><img src="${esc(p.image_url || "assets/img/news-1.jpg")}" alt="" loading="lazy"><div><small>${esc(p.category || "News")} · ${A.date(p.published_at)}</small><h3>${esc(p.title)}</h3><p>${esc(p.excerpt || "")}</p></div></a>`).join("") : '<div class="empty">No articles in this category yet.</div>'; };
  A.posts().then(r => { all = r; show(""); }).catch(() => { $("postList").innerHTML = '<div class="empty">Articles couldn\'t be loaded. Please refresh the page.</div>'; });
  document.querySelectorAll("#postFilters button").forEach(b => b.addEventListener("click", () => {
    document.querySelectorAll("#postFilters button").forEach(x => x.classList.toggle("on", x === b)); show(b.dataset.c);
  }));
}
if ($("postBody")) {
  A.post(params.get("slug")).then(p => {
    if (!p) { $("postTitle").textContent = "Article not found"; $("postBody").innerHTML = '<p><a class="btn pri" href="news.html">See all articles</a></p>'; return; }
    document.title = p.title + " | Aussie Worldwide Recruitment";
    $("postCrumb").textContent = $("postTitle").textContent = p.title;
    $("postLead").textContent = (p.category || "News") + " · " + A.date(p.published_at);
    $("postBody").innerHTML = (p.image_url ? `<img src="${esc(p.image_url)}" alt="">` : "") + '<div class="prose">' + rich(p.body) + '</div><p style="margin-top:32px"><a class="btn ghost" href="news.html">← All news and guides</a></p>';
  });
}
})();
