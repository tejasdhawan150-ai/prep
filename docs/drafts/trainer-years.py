"""Add years of experience to the trainers: Jennifer 6, Ashna 7, Samuel 6, Ritika 7.
Usage: trainer-years.py <site folder>. Safe to run twice."""
import re, sys, glob, os
root = sys.argv[1]
J, A, S, T = '6 years', '7 years', '6 years', '7 years'
E = ' of experience'
RULES = [
    # trainer cards
    (r'(<b>Jennifer</b><span>[A-Z]+ trainer)(</span>)', r'\1 · %s\2' % (J + E)),
    (r'(<b>Ashna</b><span>[A-Z]+ trainer) · (Reading and Speaking specialist</span>)', r'\1 · %s · \2' % (A + E)),
    (r'(<b>Jennifer</b><small>PrepEve Trainer · IELTS)(</small>)', r'\1 · %s\2' % (J + E)),
    (r'(<b>Ashna</b><small>PrepEve Trainer · IELTS, PTE &amp; CELPIP)(</small>)', r'\1 · %s\2' % (A + E)),
    # homepage cards, same badge as Sanjita
    (r'(<div class="rcic-badge"><span><b>With Jennifer:)', r'<div class="tr-stats"><span><b>%s</b>%s</span></div>\1' % (J, E)),
    (r'(<div class="rcic-badge"><span><b>With Ashna:)', r'<div class="tr-stats"><span><b>%s</b>%s</span></div>\1' % (A, E)),
    # sentences
    (r'Jennifer \(trainer\)', 'Jennifer (trainer, %s)' % (J + E)),
    (r'Ashna \(IELTS, PTE and CELPIP trainer\)', 'Ashna (IELTS, PTE and CELPIP trainer, %s)' % (A + E)),
    (r'(<strong>Jennifer</strong> — Trainer) known', r'\1 with %s, known' % (J + E)),
    (r'(<strong>Ashna</strong> — IELTS, PTE and CELPIP trainer) specialising', r'\1 with %s, specialising' % (A + E)),
    (r'English test trainer specialising in Reading and Speaking', 'English test trainer with %s, specialising in Reading and Speaking' % (A + E)),
    # Samuel
    (r'\bover 5 years of (teaching|experience teaching)', S + r' of \1'),
    (r'5\+ years teaching', S + ' teaching'),
    (r'5\+ years, A1–C1', S + ', A1–C1'),
    (r'5\+ years of teaching(?=\. Teaches A1)', S + ' of teaching'),
    (r'For more than five years he has taught', 'For six years he has taught'),
    # Ritika
    (r'(Ritika, a [^.<"]{0,60}?with C1-level French)(?! and 7)', r'\1 and %s' % (T + E)),
    (r'(She is a French educator with C1-level French)(?! and 7)', r'\1 and %s' % (T + E)),
    (r'(<strong>Ritika</strong> — [^.<]{0,60}?with C1-level French)(?! and 7)', r'\1 and %s' % (T + E)),
    (r'(preparation trainer with C1-level French)(?! and 7)', r'\1 and %s' % (T + E)),
    (r'(<p>French educator with C1-level French)(?! and 7)', r'\1 and %s' % (T + E)),
    (r'(<li>C1-level French</li>)(?=<li>TEF Canada</li>)', r'\1<li>%s teaching</li>' % T),
    (r'Ritika \(C1-level French, TEF and TCF Canada trainer\)', 'Ritika (C1-level French, %s, TEF and TCF Canada trainer)' % T),
    # llms.txt
    (r'Trainers: Jennifer \(IELTS\)', 'Trainers: Jennifer (IELTS; %s)' % (J + E)),
    (r'(CELPIP; Reading and Speaking specialist)\)', r'\1; %s)' % (A + E)),
    (r'(Samuel \(French, native speaker; DELF, TEF and TCF Canada)\)', r'\1; %s)' % (S + E)),
    (r'(Ritika \(French; TEF and TCF Canada, C1-level French)\)', r'\1; %s)' % (T + E)),
]
used = [0] * len(RULES); files = 0
for f in sorted(set(glob.glob(root + '/**/index.html', recursive=True)) | {root + '/llms.txt'}):
    s = o = open(f, encoding='utf-8').read()
    for i, (a, b) in enumerate(RULES):
        if '<div class="tr-stats">' in b and re.search(r'%s</b> of experience</span></div>%s' % (J if 'Jennifer' in a else A, a.strip('()')), s):
            continue
        s, n = re.subn(a, b, s); used[i] += n
    if s != o:
        open(f, 'w', encoding='utf-8').write(s); files += 1; print('  ', os.path.relpath(f, root))
print(files, 'files; rules not used:', [RULES[i][0] for i, n in enumerate(used) if not n])
