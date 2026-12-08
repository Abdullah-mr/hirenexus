# Aussie Worldwide Recruitment website

Domain: aussieworldwiderecruitment.com. Logo files are in `assets/brand/` (full logo, white version for dark backgrounds, globe mark, AWR short mark, favicons).

Homepage for Aussie Worldwide Recruitment (working name), a recruitment and Australian skilled-migration agency.

- `index.html`: the full homepage. Open it in a browser, no build step.
- The brand name is set once in the `BRAND` constant at the top of the script, so renaming updates the whole page.
- Dashed boxes are placeholder slots for photos and videos, each labelled with what goes there and its aspect ratio.
- Contact details, job listings and stats are placeholders until the client confirms them.

## Hero video

The homepage hero plays `assets/hero.mp4` (muted, looping) with `assets/hero-poster.jpg` shown while it loads. To use the client's own footage, replace those two files with the same names. Keep the video short (10 to 20 seconds), without audio, and under about 5 MB.

The current hero is a 13-second montage of four free Mixkit clips (ids 33956 glass office lobby, 15773 handshake outside an office, 46446 business people walking, 4169 business district), all used under the free Mixkit Stock Video License (https://mixkit.co/license/#videoFree).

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
