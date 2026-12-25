"""New Google titles and descriptions for the three exam fee pages. Usage: fee-titles.py <site folder>. Safe to run twice."""
import sys, re, html
root = sys.argv[1].rstrip('/')
T = {
 'how-to-book-ielts-exam': ('IELTS Exam Fee in India 2027: ₹20,900 + Retake & Refund Fees',
  'What IELTS really costs in India in 2027: ₹20,900 for the test, ₹13,900 for a One Skill Retake, ₹4,750 to change your date, and how refunds work.'),
 'pte-exam-fee': ('PTE Exam Fee in India 2027: ₹18,900, Refund & Booking Rules',
  'PTE costs ₹18,900 in India, reported to rise to ₹20,000 from 4 January 2027. See when you get a full refund, when you lose the fee, and how to book.'),
 'toefl-exam-fee': ('TOEFL Exam Fee in India 2027: ₹15,729 (IELTS Is ₹20,900)',
  'TOEFL iBT costs ₹15,729 in India, about ₹5,000 less than IELTS. See late and rescheduling fees, deadlines, and how to register step by step.'),
}
for p, (t, d) in T.items():
    f = f'{root}/{p}/index.html'; s = open(f, encoding='utf-8').read(); e = html.escape(t, quote=False)
    s, a = re.subn(r'<title>[^<]*</title>', f'<title>{e}</title>', s)
    s, b = re.subn(r'(<meta (?:property|name)="(?:og|twitter):title" content=")[^"]*', lambda m: m.group(1) + e, s)
    s, c = re.subn(r'(<meta (?:property|name)="(?:og:|twitter:)?description" content=")[^"]*', lambda m: m.group(1) + d, s)
    assert (a, b, c) == (1, 2, 3), (p, a, b, c)
    open(f, 'w', encoding='utf-8').write(s); print(p, len(t), len(d))
