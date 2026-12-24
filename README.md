# oakwit.github.io

Public website for the Oakwit iPhone app: home page, the story behind the name, privacy policy, and support page.
Plain HTML and CSS. Pictures in `img/` come from the app (tree stages, icon, screens with sample progress).

**Languages.** The English pages are the source. `python3 tools/translate.py` writes the pages in `cs/ de/ es/ fr/ it/ ro/` from `tools/<language>.json`, so never edit those pages by hand. Run it after every change to an English page; it stops when a text has no translation. The translations are machine-written and need a native speaker.

**Live at https://oakwit.github.io**, published from `main`.

When the app changes or launches:
1. Check `privacy.html` against the app again, above all after adding statistics or an ad network, and update its date.
2. After the App Store release: replace "Coming to the App Store" on the home page with the App Store link.
3. Feedback: `support.html` opens an email or a prefilled GitHub issue; the issue forms are in `.github/ISSUE_TEMPLATE`.

All rights reserved; see `LICENSE`.
