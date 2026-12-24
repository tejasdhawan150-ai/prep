# 1 January 2027 update (owner approved on 24 Dec 2026, go live 1:00 am IST)
Run on a clean copy of `main` (never on this branch, it also holds unapproved drafts):
1. `python3 covers-2027.py <site> <this branch>/assets/img` puts the 31 new covers and year labels in place (skip if already live).
2. `python3 fee-2027.py <site>` drops the "₹19,000 if booked by 31 December 2026" wording on 52 files. Lines it prints at the end are the ones left on purpose.
3. Run the site check, then publish only the changed files.
