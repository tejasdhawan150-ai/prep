# 2027 update: PUBLISHED on 31 December 2026 (PR #382), one day early on the owner's request. Do not run these scripts again.
Run on a clean copy of `main` (never on this branch, it also holds unapproved drafts):
1. `python3 covers-2027.py <site> <this branch>/assets/img` puts the 31 new covers and year labels in place (skip if already live).
2. `python3 fee-2027.py <site>` drops the "₹19,000 if booked by 31 December 2026" wording on 52 files. Lines it prints at the end are the ones left on purpose.
3. Run the site check, then publish only the changed files.

## Prices abroad (owner rule, 23 and 26 Dec 2026)
Visitors outside India never see rupee coaching prices. They see round figures about 10 to 15% above the Indian price, in their own currency. After any script that adds or changes a course price (for example the version 3 boxes), run `python3 -I docs/drafts/prices-abroad.py <site>` last.
