/* AWR Assistant: a free, guided chat helper for a static site.
   No external service. Answers common questions and collects an enquiry,
   which opens in the visitor's email app addressed to ENQUIRY_EMAIL.
   Edit the settings and answers below; everything else is layout. */
(() => {
const CFG = window.AWR_CONFIG || {};   /* email and phone numbers are set in assets/config.js */
const ENQUIRY_EMAIL = CFG.enquiryEmail || "hello@aussieworldwiderecruitment.com";
const PHONE_AU = CFG.phoneAU || "1300 555 555", PHONE_INTL = CFG.phoneIntl || "+61 2 5550 1234";
const BOT_NAME = "AWR Assistant";

const DIVS = [
  ["Migration", "migration"], ["Engineering", "engineering"], ["Automotive", "automotive"],
  ["Scientific", "scientific"], ["Agriculture", "agriculture"], ["Trades and labour", "trades"],
  ["Health", "healthcare"], ["Care and disability", "care"], ["Hospitality", "hospitality"],
  ["Mining", "mining"], ["IT", "it"]
];
const L = (t, h) => `<a href="${h}">${t}</a>`;

/* Each topic: text (HTML), and the quick replies offered after it. */
const T = {
  start: { text: "Hi, I'm the " + BOT_NAME + ". I can answer common questions or pass your enquiry to our team. What brings you here today?",
    opts: ["employer", "jobseeker", "visa", "divisions", "europe", "human"] },
  employer: { text: "We recruit for employers across Australia, Europe and around the world. You tell us the role, we find and screen local and international candidates, and for Australian roles we can handle visa sponsorship too.",
    opts: ["process", "sponsor", "divisions", "enquiry:Employer"] },
  process: { text: "It works in three steps:<br><b>1.</b> Tell us what you need.<br><b>2.</b> We find and screen candidates.<br><b>3.</b> We manage the hiring and any visa support.<br>Most employers start by sending us the role details.",
    opts: ["enquiry:Employer", "sponsor", "main"] },
  sponsor: { text: "To sponsor an overseas worker in Australia, employers usually use the Skills in Demand visa (subclass 482) for temporary roles, the Employer Nomination Scheme (subclass 186) for permanent roles, the regional subclass 494, or a labour agreement. We help you choose the right one and prepare the application. See " + L("migration services", "index.html#migration") + ".",
    opts: ["enquiry:Employer", "visa", "main"] },
  jobseeker: { text: "We place people in roles across Australia, Europe and around the world in eleven industries. You can " + L("browse current jobs", "index.html#jobs") + " or send us your details and the kind of work you're after. We never charge candidates for a job offer.",
    opts: ["divisions", "visa", "enquiry:Jobseeker", "main"] },
  visa: { text: "We help with Australian visas, including:<br>• Employer sponsored: 482, 186, 494 and labour agreements<br>• Skilled: 189, 190 and 491<br>• Regional permanent: 191<br>• Other visas and general consulting<br>Every case is different, so our team checks your situation before advising. This chat is general information, not migration advice.",
    opts: ["enquiry:Visa applicant", "sponsor", "main"] },
  europe: { text: "For roles in Europe we handle recruitment: finding, screening and placing candidates. Our visa services cover Australia only, so ask our team about the right-to-work rules for the European country you have in mind.",
    opts: ["enquiry:Employer", "enquiry:Jobseeker", "main"] },
  divisions: { text: "We have eleven specialist divisions. Pick one to see its page:<div class=\"awr-divs\">" + DIVS.map(d => L(d[0], "recruitment-" + d[1] + ".html")).join("") + "</div>",
    opts: ["employer", "jobseeker", "main"] },
  human: { text: "Happy to put you in touch. Inside Australia call " + L(PHONE_AU, "tel:" + PHONE_AU.replace(/\s/g, "")) + ", from overseas call " + L(PHONE_INTL, "tel:" + PHONE_INTL.replace(/\s/g, "")) + ", or email " + L(ENQUIRY_EMAIL, "mailto:" + ENQUIRY_EMAIL) + ". Or leave your details here and we'll get back to you.",
    opts: ["enquiry:", "main"] },
  scam: { text: "We never ask candidates to pay for a job offer. If someone claiming to be from us asks you for money, don't pay. Call us on " + PHONE_AU + " first.",
    opts: ["human", "main"] },
  about: { text: "Aussie Worldwide Recruitment is an Australian-based recruitment and skilled migration agency. We connect skilled people with employers across Australia, Europe and around the world. " + L("Read more about us", "about-us.html") + ".",
    opts: ["divisions", "human", "main"] },
  main: { text: "What else can I help with?", opts: ["employer", "jobseeker", "visa", "divisions", "europe", "human"] }
};
const LABEL = { employer: "I'm hiring", jobseeker: "I'm looking for work", visa: "Visa questions", divisions: "Industries we cover",
  europe: "Jobs in Europe", human: "Talk to a person", process: "How it works", sponsor: "Sponsoring a worker", main: "Back to start", scam: "Is this a scam?", about: "About us" };

/* Free-text matching: first rule whose words appear wins. */
const RULES = [
  [/scam|fake|pay(ing)? for (a )?job|money/i, "scam"],
  [/europe|germany|uk\b|ireland|netherlands|poland|france|spain|italy|eu\b/i, "europe"],
  [/sponsor|482|186|494|labour agreement|nominat/i, "sponsor"],
  [/visa|migrat|pr\b|permanent|189|190|491|191|citizen|skills assess/i, "visa"],
  [/hire|hiring|recruit|staff|vacanc|worker|employer|candidate/i, "employer"],
  [/job|work|resume|cv\b|career|apply|position|role/i, "jobseeker"],
  [/how.*work|process|step/i, "process"],
  [/industr|division|sector|mining|hospitality|care|disab|nurse|engineer|trade|farm|agri|it\b|tech|auto|mechanic|scien|health|chef/i, "divisions"],
  [/human|person|agent|call|phone|contact|talk|speak|email/i, "human"],
  [/who are you|about|company/i, "about"],
  [/^(hi|hello|hey|g'?day)\b/i, "main"]
];

const css = `
.awr-fab{position:fixed;right:20px;bottom:20px;z-index:60;display:flex;align-items:center;gap:10px;border:0;border-radius:999px;padding:14px 20px 14px 16px;background:#006fff;color:#fff;font:600 15px/1 Inter,system-ui,sans-serif;box-shadow:0 10px 28px rgba(21,41,86,.35);cursor:pointer;transition:background .2s,transform .2s}
.awr-fab:hover{background:#1949b4;transform:translateY(-2px)}
.awr-fab svg{width:22px;height:22px;flex:none}
.awr-fab .awr-dot{position:absolute;top:6px;right:8px;width:10px;height:10px;border-radius:50%;background:#facc15;border:2px solid #006fff}
.awr-chat{position:fixed;right:20px;bottom:20px;z-index:61;width:380px;max-width:calc(100vw - 32px);height:min(600px,calc(100vh - 40px));display:flex;flex-direction:column;background:#fff;border-radius:18px;box-shadow:0 24px 60px rgba(21,41,86,.35);overflow:hidden;font:15px/1.5 Inter,system-ui,sans-serif;color:#152956}
.awr-chat[hidden],.awr-fab[hidden]{display:none}
.awr-head{display:flex;align-items:center;gap:12px;padding:16px 18px;background:#152956;color:#fff}
.awr-head .av{width:38px;height:38px;border-radius:50%;background:#1a408e;display:grid;place-items:center;flex:none}
.awr-head .av svg{width:28px;height:28px}
.awr-head b{display:block;font-size:16px}.awr-head small{opacity:.8;font-size:13px}
.awr-head .x{margin-left:auto;background:none;border:0;color:#fff;width:36px;height:36px;border-radius:50%;cursor:pointer;font-size:22px;line-height:1}
.awr-head .x:hover{background:rgba(255,255,255,.12)}
.awr-log{flex:1;overflow-y:auto;padding:18px 16px;background:#eef7ff;display:flex;flex-direction:column;gap:10px}
.awr-msg{max-width:86%;padding:11px 14px;border-radius:14px;background:#fff;box-shadow:0 1px 2px rgba(21,41,86,.08);overflow-wrap:anywhere}
.awr-msg a{color:#006fff;font-weight:600}.awr-msg a:hover{color:#1949b4}
.awr-msg.me{align-self:flex-end;background:#006fff;color:#fff;border-bottom-right-radius:4px}
.awr-msg.bot{border-bottom-left-radius:4px}
.awr-divs{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.awr-divs a{padding:5px 10px;border-radius:999px;background:#daedff;text-decoration:none;font-size:13px}
.awr-opts{display:flex;flex-wrap:wrap;gap:8px;margin-top:2px}
.awr-opts button{border:1.5px solid #006fff;background:#fff;color:#006fff;border-radius:999px;padding:7px 13px;font:600 14px Inter,system-ui,sans-serif;cursor:pointer}
.awr-opts button:hover,.awr-opts button:focus-visible{background:#006fff;color:#fff}
.awr-opts button.pri{background:#006fff;color:#fff}.awr-opts button.pri:hover{background:#1949b4;border-color:#1949b4}
.awr-sum{margin:6px 0 10px;font-size:14px}.awr-sum div{border-top:1px solid #daedff;padding:4px 0}
.awr-in{display:flex;gap:8px;padding:12px;border-top:1px solid #daedff;background:#fff}
.awr-in input{flex:1;min-width:0;border:1.5px solid #daedff;border-radius:999px;padding:10px 14px;font:15px Inter,system-ui,sans-serif;color:#152956}
.awr-in input:focus{outline:none;border-color:#006fff}
.awr-in button{border:0;border-radius:50%;width:42px;height:42px;background:#006fff;color:#fff;cursor:pointer;display:grid;place-items:center;flex:none}
.awr-in button:hover{background:#1949b4}.awr-in button svg{width:18px;height:18px}
.awr-foot{padding:0 12px 10px;background:#fff;font-size:11.5px;color:#5b6b8c;text-align:center}
.awr-typing{display:inline-flex;gap:4px}.awr-typing i{width:7px;height:7px;border-radius:50%;background:#9fb3d6;animation:awrb 1s infinite}
.awr-typing i:nth-child(2){animation-delay:.15s}.awr-typing i:nth-child(3){animation-delay:.3s}
@keyframes awrb{0%,60%,100%{opacity:.35;transform:none}30%{opacity:1;transform:translateY(-3px)}}
@media(max-width:480px){.awr-fab{right:14px;bottom:14px;padding:14px}.awr-fab span{display:none}
 .awr-chat{right:0;bottom:0;width:100vw;max-width:100vw;height:100%;height:100dvh;border-radius:0}}
@media(prefers-reduced-motion:reduce){.awr-fab,.awr-typing i{transition:none;animation:none}}`;

const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1 1 21 12z"/><path d="M8.5 11h.01M12 11h.01M15.5 11h.01"/></svg>';
const MARK = '<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><circle cx="30" cy="33" r="17"/><ellipse cx="30" cy="33" rx="7.5" ry="17"/><path d="M13.5 28h33M13.5 38h33"/></g><path d="M11.5 45c9 10 28 10 37.5-3 4-5 6-11 6-17" fill="none" stroke="#006fff" stroke-width="5" stroke-linecap="round"/><path d="M55 9.5l2.2 4.6 5 .7-3.6 3.5.9 5-4.5-2.4-4.5 2.4.9-5-3.6-3.5 5-.7z" fill="#facc15"/></svg>';
const SEND = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';

const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
const fab = document.createElement("button");
fab.className = "awr-fab"; fab.type = "button"; fab.setAttribute("aria-label", "Open chat with " + BOT_NAME);
fab.innerHTML = ICON + "<span>Chat with us</span><i class=\"awr-dot\" aria-hidden=\"true\"></i>";
const box = document.createElement("div");
box.className = "awr-chat"; box.hidden = true; box.setAttribute("role", "dialog"); box.setAttribute("aria-label", BOT_NAME);
box.innerHTML = `<div class="awr-head"><span class="av">${MARK}</span><div><b>${BOT_NAME}</b><small>Aussie Worldwide Recruitment</small></div><button class="x" type="button" aria-label="Close chat">×</button></div>
<div class="awr-log" aria-live="polite"></div>
<form class="awr-in"><input type="text" placeholder="Type a question…" aria-label="Type a message" autocomplete="off"><button type="submit" aria-label="Send">${SEND}</button></form>
<div class="awr-foot">General information only, not migration advice.</div>`;
document.body.append(fab, box);
const log = box.querySelector(".awr-log"), form = box.querySelector("form"), input = form.querySelector("input");
const esc = s => s.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
let started = false, flow = null, busy = false;

const scroll = () => { log.scrollTop = log.scrollHeight; };
const clearOpts = () => log.querySelectorAll(".awr-opts").forEach(o => o.remove());
function add(html, who) { const d = document.createElement("div"); d.className = "awr-msg " + who; d.innerHTML = html; log.appendChild(d); scroll(); return d; }
function say(html, opts) {
  busy = true;
  const t = add('<span class="awr-typing" aria-label="typing"><i></i><i></i><i></i></span>', "bot");
  setTimeout(() => { t.innerHTML = html; busy = false; if (opts && opts.length) options(opts); scroll(); }, reduce ? 0 : 450);
}
function options(list) {
  const w = document.createElement("div"); w.className = "awr-opts";
  list.forEach(o => {
    const b = document.createElement("button"); b.type = "button";
    if (typeof o === "object") { b.textContent = o.label; if (o.pri) b.className = "pri"; b.onclick = () => { clearOpts(); add(esc(o.label), "me"); o.go(); }; }
    else if (o.startsWith("enquiry:")) { b.textContent = "Leave an enquiry"; b.className = "pri"; b.onclick = () => { clearOpts(); add("Leave an enquiry", "me"); startEnquiry(o.slice(8)); }; }
    else { b.textContent = LABEL[o]; b.onclick = () => { clearOpts(); add(esc(LABEL[o]), "me"); topic(o); }; }
    w.appendChild(b);
  });
  log.appendChild(w); scroll();
}
function topic(k) { say(T[k].text, T[k].opts); }

/* Enquiry flow: asks one question at a time, then shows a summary. */
const STEPS = [
  { k: "type", q: "Are you an employer, a jobseeker or a visa applicant?", choices: ["Employer", "Jobseeker", "Visa applicant"] },
  { k: "name", q: "What's your name?" },
  { k: "email", q: "And your email address, so we can reply?", check: v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) || "That doesn't look like an email address. Could you check it?" },
  { k: "phone", q: "A phone number, with country code? (Type \"skip\" if you'd rather not.)", optional: true },
  { k: "msg", q: "Finally, how can we help? For example the role you're hiring for, the job you want, or your visa question." }
];
function startEnquiry(type) {
  flow = { i: 0, data: {} };
  if (type) { flow.data.type = type; flow.i = 1; }
  say("Great, I'll take a few details and pass them to our team. " + STEPS[flow.i].q, STEPS[flow.i].choices);
  if (!STEPS[flow.i].choices) setTimeout(() => input.focus(), reduce ? 0 : 460);
}
function stepAnswer(v) {
  const s = STEPS[flow.i];
  if (s.optional && /^(skip|no|none|-)$/i.test(v)) v = "";
  if (s.check && s.check(v) !== true) { say(s.check(v)); return; }
  flow.data[s.k] = v; flow.i++;
  if (flow.i < STEPS.length) { const n = STEPS[flow.i]; say(n.q, n.choices); }
  else finishEnquiry();
}
function finishEnquiry() {
  const d = flow.data; flow = null;
  const rows = [["Enquiry type", d.type], ["Name", d.name], ["Email", d.email], ["Phone", d.phone || "Not given"], ["Message", d.msg]];
  const body = rows.map(r => r[0] + ": " + r[1]).join("\n") + "\n\nSent from the website chat (" + location.pathname.split("/").pop() + ")";
  const href = "mailto:" + ENQUIRY_EMAIL + "?subject=" + encodeURIComponent("Website enquiry: " + d.type + ", " + d.name) + "&body=" + encodeURIComponent(body);
  say("Thanks, " + esc(d.name.split(" ")[0]) + ". Here's your enquiry:<div class=\"awr-sum\">" + rows.map(r => "<div><b>" + r[0] + ":</b> " + esc(r[1])).join("</div>") + "</div></div>Press <b>Send enquiry</b> and our team will reply to " + esc(d.email) + ".", [
    { label: "Send enquiry", pri: true, go: async () => {
      const live = window.AWR && window.AWR.live;
      if (!live) { location.href = href; say("Your email app should open with the enquiry ready to send. If it didn't, email " + L(ENQUIRY_EMAIL, "mailto:" + ENQUIRY_EMAIL) + " or call " + PHONE_AU + ".", ["main"]); return; }
      try {
        await window.AWR.submit("enquiries", { kind: "chat", name: d.name, email: d.email, phone: d.phone || null, subject: d.type, message: d.msg, source_page: location.pathname.split("/").pop() || "index.html" });
        say("Sent. Thank you! Our team will be in touch at " + esc(d.email) + " soon.", ["main"]);
      } catch (e) { location.href = href; say("Something went wrong sending it here, so your email app should open with the enquiry ready instead. You can also call " + PHONE_AU + ".", ["main"]); }
    } },
    { label: "Start again", go: () => startEnquiry(d.type) },
    { label: "Back to start", go: () => topic("main") }
  ]);
}

function freeText(v) {
  if (flow) { const s = STEPS[flow.i]; if (s.choices) { const m = s.choices.find(c => c.toLowerCase().startsWith(v.toLowerCase().slice(0, 3))); if (m) v = m; else { say("Please pick one of the options: " + s.choices.join(", ") + ".", s.choices); return; } } return stepAnswer(v); }
  if (/enquir|quote|leave (my )?details|get in touch|call me back|apply/i.test(v)) return startEnquiry("");
  const r = RULES.find(([re]) => re.test(v));
  if (r) return topic(r[1]);
  say("I'm not sure I understood that. I can help with hiring, jobs, Australian visas and our industries, or our team can answer you directly.", ["employer", "jobseeker", "visa", "enquiry:", "human"]);
}
/* Choice buttons inside the enquiry flow (employer / jobseeker / visa applicant) */
const _options = options;
options = function (list) {
  if (flow && STEPS[flow.i] && STEPS[flow.i].choices === list) return _options(list.map(c => ({ label: c, go: () => stepAnswer(c) })));
  return _options(list);
};

function open() {
  box.hidden = false; fab.hidden = true;
  if (!started) { started = true; topic("start"); }
  setTimeout(() => input.focus(), 50);
}
function close() { box.hidden = true; fab.hidden = false; fab.focus(); }
fab.addEventListener("click", open);
box.querySelector(".x").addEventListener("click", close);
document.addEventListener("keydown", e => { if (e.key === "Escape" && !box.hidden) close(); });
form.addEventListener("submit", e => {
  e.preventDefault(); const v = input.value.trim(); if (!v || busy) return;
  input.value = ""; clearOpts(); add(esc(v), "me"); freeText(v);
});
/* Any link on the page to #chat opens the assistant */
document.addEventListener("click", e => { const a = e.target.closest('a[href$="#chat"]'); if (a) { e.preventDefault(); open(); } });
})();
