# Aussie Worldwide Recruitment website

Domain: aussieworldwiderecruitment.com. Logo files are in `assets/brand/` (full logo, white version for dark backgrounds, globe mark, AWR short mark, favicons).

Homepage for Aussie Worldwide Recruitment (working name), a recruitment and Australian skilled-migration agency.

- `index.html`: the full homepage. Open it in a browser, no build step.
- The brand name is set once in the `BRAND` constant at the top of the script, so renaming updates the whole page.
- Dashed boxes are placeholder slots for photos and videos, each labelled with what goes there and its aspect ratio.
- Contact details, job listings and stats are placeholders until the client confirms them.

## Hero image

The homepage hero shows a still photo, `assets/img/hero-handshake.jpg` (the client asked for no moving video there, so visitors can read the content). To use the client's own photo, replace that file with the same name, ideally at least 1600 px wide.

The current photo is a still frame from the free Mixkit clip "Close up of a handshake between two colleagues" (id 46755), used under the free Mixkit Stock Video License (https://mixkit.co/license/#videoFree).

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
