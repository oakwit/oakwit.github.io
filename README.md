# oakwit.github.io

Public website for the Oakwit iPhone app: home page, the story behind the name, privacy policy, and support page.
Plain HTML and CSS. Pictures in `img/` come from the app (tree stages, icon, screens with sample progress).

**Languages.** The English pages are the source. `python3 tools/translate.py` writes the pages in `cs/ de/ es/ fr/ it/ ro/` from `tools/<language>.json`, so never edit those pages by hand. Run it after every change to an English page; it stops when a text has no translation. The translations are machine-written and need a native speaker.

**Status: draft, online at https://oakwit.github.io** (published from `main`). Every page carries `noindex` and a DRAFT banner.

Before the App Store release:
1. Check `privacy.html` against the app again, above all after adding statistics or an ad network.
2. Fill every highlighted `[placeholder]`: developer name, business address, dates, how long support emails and statistics are kept, App Store link.
3. Remove the DRAFT banners and `noindex` tags.
4. Feedback: `support.html` opens an email or a prefilled GitHub issue; the issue forms are in `.github/ISSUE_TEMPLATE`.
5. Before ads go live: add `app-ads.txt` in this folder with the line AdMob shows (Apps → View all apps → app-ads.txt).

All rights reserved; see `LICENSE`.
