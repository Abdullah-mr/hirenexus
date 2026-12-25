# Aussie Worldwide Recruitment website

Domain: aussieworldwiderecruitment.com. Logo files are in `assets/brand/` (full logo, white version for dark backgrounds, globe mark, AWR short mark, favicons).

Homepage for Aussie Worldwide Recruitment (working name), a recruitment and Australian skilled-migration agency.

- `index.html`: the full homepage. Open it in a browser, no build step.
- The brand name is set once in the `BRAND` constant at the top of the script, so renaming updates the whole page.
- Dashed boxes are placeholder slots for photos and videos, each labelled with what goes there and its aspect ratio.
- Contact details, job listings and stats are placeholders until the client confirms them.

## Hero background

The homepage hero has no photo or video (the client asked for a calm background so visitors can read the text). It uses brand-colour artwork drawn by a small script at the bottom of `index.html` (look for "hero background art").

## Photos and video clips

Every photo in `assets/img/` and clip in `assets/video/` comes from free Mixkit stock videos (https://mixkit.co), used under the free Mixkit Stock Video License. Photos are still frames from those clips. Each clip in `assets/video/` has a matching `.jpg` poster with the same name. To replace any of them, drop in a new file with the same name.

## Pages and shared files

- `index.html` (homepage) plus four About pages: `about-capabilities.html`, `about-team.html`, `about-mission.html`, `about-testimonials.html`.
- Styles are shared in `assets/site.css`, and the menu, brand name and testimonial filter are in `assets/site.js`.
- The menu, footer and About page content live in `tools/build_pages.py`. After editing it, run `python3 tools/build_pages.py` to regenerate the pages.
- Team profiles and testimonials are sample content until the client supplies real names, MARN numbers and reviews.
- Eleven recruitment division pages (`recruitment-*.html`) are generated from `tools/divisions.py`, which holds each division's name, icon colour, roles, text and sample jobs.

## Chat assistant
`assets/chat.js` adds the "AWR Assistant" chat button to every page. It is free and needs no outside service: it answers common questions and collects an enquiry, which opens in the visitor's email app addressed to `ENQUIRY_EMAIL` (set at the top of the file, along with the phone numbers). Answers live in the `T` object in the same file.

## Full site and admin portal (December 2026)

The site now covers everything a recruitment and migration agency needs:

- **Migration**: overview, employer sponsored, skilled, regional, labour agreements, other visas, immigration consulting, free visa assessment form.
- **Employers**: overview, submit a vacancy form, executive search, employer FAQs.
- **Candidates**: overview, job search (`jobs.html`), job details with apply and resume upload (`job.html?id=`), submit resume, job alerts, jobseeker FAQs.
- **Resources**: news and guides (`news.html`, `post.html?slug=`).
- **Contact**, legal pages (privacy, terms, disclaimer, code of conduct; drafts to be reviewed by a lawyer) and `sitemap.html`.
- **Admin portal**: `admin.html`. Staff sign in to manage jobs, applications (with resume downloads), employer vacancies, enquiries (contact, chat, visa assessments, executive search, consultations), job alert subscribers and news articles, with statuses, private notes and CSV export.

### How the data works

- `assets/config.js` holds the Supabase project URL and publishable key. While they are empty, the site runs in **demo mode**: sample jobs and articles come from `assets/seed.js` and form submissions are saved only in the visitor's browser.
- `assets/data.js` is the only file that talks to the database. `assets/forms.js` sends every `form[data-table]`, and `assets/pages.js` draws the job and news pages.
- `tools/supabase-setup.sql` creates the tables, security rules (visitors can only submit, never read submissions) and the private `resumes` storage bucket.
- To make someone an administrator, create their user in Supabase (Authentication, Users), then run the `insert into public.admins ...` line at the end of the setup file with their email.

Page content lives in `tools/site_pages.py` (new pages), `tools/build_pages.py` (nav, footer, About pages) and `tools/divisions.py`. Run `python3 tools/build_pages.py` after editing.
