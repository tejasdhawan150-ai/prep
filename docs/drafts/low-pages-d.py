#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD, not published. Low-view pages, part D: 8 immigration city pages (a local section, new FAQs, official source lines) and links to pages that almost no other page linked to.
Titles, H1, descriptions, forms, prices and existing wording are not touched. Safe to run twice. Run after low-pages-a, -b and -c.
Usage: python3 -I low-pages-d.py <site>"""
import html, json, os, re, sys
R = sys.argv[1]
DAY, ISO = '1 January 2027', '2027-01-01'
RATE = 64                                     # rupees to one Canadian dollar, December 2026, rounded
IRCC = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/'
def rs(cad): return '₹' + format(int(round(cad * RATE, -2)), ',')            # under one lakh only
def a(url, text): return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'
def src(*links): return '<p class="srcline">Official source: ' + ' · '.join(a(u, t) for u, t in links) + '</p>\n'
def table(cap, head, rows, fit=True):
    h = ''.join(f'<th scope="col">{x}</th>' for x in head)
    b = ''.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table class="cmp"{" style=" + chr(34) + "min-width:0" + chr(34) if fit else ""}><caption>{cap}</caption><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>\n'
def ol(*x): return '<ol>' + ''.join(f'<li>{i}</li>' for i in x) + '</ol>\n'
def ul(*x): return '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>\n'
P = {}   # slug: (sections [(put before this h2 id, html)], faqs [(question, answer)], extra lines for "On this page")

REG = ('https://register.college-ic.ca/', 'College public register')
FEES = ('https://ircc.canada.ca/english/information/fees/fees.asp', 'IRCC fee list')
SPW = (IRCC + 'work-canada/special-instructions/spouses-dependent-children/eligibility.html', 'IRCC, open work permits for family of workers')
SPS = (IRCC + 'study-canada/work/help-your-spouse-common-law-partner-work-canada.html', 'IRCC, work permits for spouses of students')
C = 'canada-immigration-consultant-'
P[C + 'mumbai'] = ([('steps',
 '<h2 id="iccrc">What does “ICCRC registered” mean on a Mumbai consultant’s board?</h2>\n'
 '<p>It means the board is out of date. ICCRC was the old regulator. On 23 November 2021 it became the College of Immigration and Citizenship Consultants. A consultant’s licence is now on the College’s public register, so check the register and not the logo.</p>\n'
 + ol('Ask for the consultant’s full name and licence number. A licence number starts with R and has six digits, like ours: R710792.', 'Search the name on the College’s register.', 'Look for the status “Active” and “Yes” under “Entitled to Practise”.', 'Make sure the same person signs your forms, not a salesperson.')
 + src(REG, ('https://college-ic.ca/protecting-the-public/find-an-immigration-consultant', 'College, find a consultant')))],
 [('How do I find ICCRC registered consultants in Mumbai?', 'Search for an RCIC instead. ICCRC became the College of Immigration and Citizenship Consultants on 23 November 2021, and every licensed consultant is on the College’s public register.'),
  ('Which Canada files can you help with from Mumbai and Thane?', 'Our RCIC helps online with Express Entry, provincial nominations, study permits, work permits, spouse sponsorship and visitor visas. We do not sell job offers.')])
P[C + 'kochi'] = ([('steps',
 '<h2 id="routes">Which Canada route fits you from Kochi or Ernakulam?</h2>\n'
 '<p>It depends on who is moving first. If your husband or wife is already studying or working in Canada, look at the spouse open work permit (SOWP). If you are moving on your own skills, look at Express Entry or a provincial nomination (PNP).</p>\n'
 + table('Canada routes people in Kerala ask about most', ['Route', 'Who it suits', 'IRCC fee'], [
  ['Spouse open work permit (SOWP)', 'Your partner studies in a master’s of 16 months or more, a doctorate or certain professional programs, or works in certain skilled jobs', 'CAD 255, plus CAD 85 biometrics'],
  ['Work permit', 'You have a job offer from a Canadian employer, such as a hospital or care home', 'CAD 155, plus CAD 85 biometrics'],
  ['<a href="/pnp-canada">Provincial nomination (PNP)</a>', 'A province needs your skills. A nomination linked to Express Entry adds 600 CRS points', 'Each province sets its own fee'],
  ['<a href="/crs-calculator">Express Entry</a>', 'You have skilled work, a degree or diploma, and a strong English or French score', 'CAD 1,590 for the main applicant']])
 + src(SPS, SPW, FEES))],
 [('Can I get a spouse open work permit (SOWP) from Kochi?', 'Yes, if your husband or wife in Canada meets IRCC’s rules. For students, that means a master’s program of 16 months or more, a doctoral program or certain professional programs. For workers, it means a management or professional job (TEER 0 or 1) or certain TEER 2 and 3 jobs. Other conditions apply, so have both files checked together.'),
  ('Do you help people in Ernakulam, Thrissur and Trivandrum?', 'Yes. All our consultations are online and on WhatsApp, so it makes no difference where in Kerala you live. You travel only for biometrics, in Bengaluru or Chennai.')])
P[C + 'pune'] = ([('licence',
 '<h2 id="family">How can your family in Pune join you in Canada?</h2>\n'
 '<p>There are three different files, and people often mix them up. A spouse who wants to work applies for an open work permit (SOWP). A spouse who will stay for good is sponsored for PR. Parents come on a super visa or a visitor visa.</p>\n'
 + table('Family routes from Pune', ['Who is joining you', 'Which file', 'IRCC fee'], [
  ['Husband or wife, while you study or work', 'Spouse open work permit (SOWP), if your program or job qualifies', 'CAD 255, plus CAD 85 biometrics'],
  ['Husband or wife, for good', '<a href="/spousal-sponsorship-canada">Spousal sponsorship</a>, if you are a citizen or permanent resident', 'CAD 1,260'],
  ['Parents or grandparents, for long stays', '<a href="/super-visa-canada">Super visa</a>, up to 5 years at a time', 'CAD 100, plus CAD 85 biometrics'],
  ['Parents, for a short visit', '<a href="/canada-visitor-visa-india">Visitor visa</a>, usually up to 6 months', 'CAD 100, plus CAD 85 biometrics']])
 + src(SPS, SPW, FEES))],
 [('What is a SOWP for Canada?', 'SOWP is short for spouse open work permit. It lets the husband, wife or common-law partner of some students and workers in Canada work for almost any employer. It costs CAD 255, plus CAD 85 for biometrics.'),
  ('Do you help with family sponsorship and PNP files from Pune?', 'Yes. Our RCIC (licence R710792) works online on spousal sponsorship, super visas, provincial nominations and Express Entry for clients in Pune and Pimpri-Chinchwad.')])
P[C + 'jalandhar'] = ([('steps',
 '<h2 id="file">What goes into a Canada study visa file from Jalandhar?</h2>\n'
 '<p>Most students prepare it in this order:</p>\n'
 + ol('<b>Acceptance letter</b> from a college or university that may take international students (a designated learning institution).', '<b>Provincial attestation letter</b>, which most students need. Your college usually arranges it.', '<b>English score.</b> See <a href="/ielts-score-for-canada-student-visa">which score a Canada student visa needs</a>.', '<b>Proof of funds</b> for tuition, living costs and travel, with papers that show where the money came from.', '<b>Study plan</b> that explains why this course, why Canada and what comes next.', '<b>Pay CAD 235</b>: CAD 150 for the study permit and CAD 85 for biometrics.', '<b>Biometrics</b> at the VFS Global centre in Jalandhar, within 30 days of your letter.')
 + '<p>A good consultant checks that these papers agree with each other. Many weak files have a funds letter, a study plan and a form that tell three different stories.</p>\n' + src((IRCC + 'study-canada/study-permit/prepare.html', 'IRCC, study permit documents'), REG))],
 [('How do I check a licensed RCIC in Jalandhar?', 'Search the consultant’s name on the College of Immigration and Citizenship Consultants public register. The status should be “Active”, with “Yes” under “Entitled to Practise”. An agent who only handles college admissions is not the same as a licensed consultant.'),
  ('Can a consultant in Jalandhar promise me a Canada study visa?', 'No. Only an IRCC officer decides. Walk away from anyone who promises a visa or asks you to use papers that are not yours.')])
P[C + 'bangalore'] = ([('steps',
 '<h2 id="who">RCIC, lawyer or agency: who can advise you in Bangalore?</h2>\n'
 '<p>Only a licensed person can charge you for Canadian immigration advice. Many agencies in Bangalore are sales offices, so ask who will sign your file.</p>\n'
 + table('Who may charge for Canadian immigration advice', ['Who', 'Where to check them'], [
  ['RCIC (Regulated Canadian Immigration Consultant)', 'College of Immigration and Citizenship Consultants public register'],
  ['Canadian lawyer or paralegal', 'The law society of their province'], ['Quebec notary', 'Chambre des notaires du Québec'],
  ['Agency, “visa expert” or ICCRC logo with no name', 'Ask for the licensed person’s name. ICCRC closed in 2021, when the College replaced it']])
 + '<h3 id="transfer">Does your company have an office in Canada?</h3>\n<p>Then ask your HR team about an intra-company transfer before you spend money on job portals. Some of these transfers do not need an LMIA. Read <a href="/canada-work-permit-india">how a Canada work permit works from India</a>.</p>\n' + src(REG))],
 [('What is an ICCRC registered consultant in Bangalore?', 'ICCRC is the old name of the regulator. It became the College of Immigration and Citizenship Consultants on 23 November 2021. Today, look for an RCIC with an active licence on the College’s public register.'),
  ('Can you help with a Canada work permit from Bangalore?', 'Yes. Our RCIC (licence R710792) checks the job offer and prepares the application online. We do not find jobs. An employer-specific permit costs CAD 155, plus CAD 85 for biometrics.')])
P[C + 'hyderabad'] = ([('steps',
 '<h2 id="compare">Canada consultancy or licensed consultant: what is the difference in Hyderabad?</h2>\n'
 '<p>A consultancy is a business. A licensed consultant is a person. Only the person can hold the licence, so a well-known name on the board tells you nothing about who will handle your file.</p>\n'
 + table('What to ask a Canada consultancy in Hyderabad', ['Ask this', 'A good answer', 'A bad answer'], [
  ['Who is my RCIC?', 'A full name and a licence number', '“Our company is registered”'], ['Are you ICCRC registered?', '“The College replaced ICCRC in 2021. Here is my register page”', 'An old ICCRC certificate'],
  ['Will I get PR?', '“IRCC decides. Here is your likely score”', '“100% sure”'], ['Who holds my IRCC login?', '“You do, and you see every form”', '“You do not need it”']])
 + src(REG))],
 [('Are there ICCRC registered immigration consultants in Hyderabad?', 'The name has changed. ICCRC became the College of Immigration and Citizenship Consultants on 23 November 2021. Look for an RCIC on the College’s public register, with an “Active” status.'),
  ('Can you help with a student visa or a spouse work permit from Hyderabad?', 'Yes. Our RCIC works online on study permits and on spouse open work permits (SOWP). A study permit costs CAD 150 and a spouse open work permit costs CAD 255. Biometrics add CAD 85.')])
P[C + 'surat'] = ([('steps',
 '<h2 id="fees">What does each Canada visa cost from Surat?</h2>\n'
 '<p>These are IRCC’s own fees. You pay them to the Canadian government, whichever consultant you use.</p>\n'
 + table('IRCC fees for one adult, with biometrics', ['Visa', 'Fee', 'About, in rupees'], [
  ['Visitor or business visit', 'CAD 185', rs(185)], ['Super visa for parents', 'CAD 185', rs(185)], ['Study permit', 'CAD 235', rs(235)], ['Work permit (one employer)', 'CAD 240', rs(240)], ['Open work permit for a spouse', 'CAD 340', rs(340)]])
 + f'<p>We used ₹{RATE} for one Canadian dollar. Add your own travel to Ahmedabad or Mumbai for biometrics. See all <a href="/canada-visa-fees">Canada visa fees</a>.</p>\n' + src(FEES))],
 [('Which consultancy is best for Canada in Surat?', 'Choose one where a licensed person handles your file. Ask for the RCIC’s name, search it on the College’s public register, and ask for the consultant’s fee and IRCC’s fee as two separate amounts.'),
  ('Can you help students in Surat with a Canada student visa?', 'Yes. Our RCIC (licence R710792) checks your college choice, funds and study plan online before you apply. IRCC’s fee is CAD 150, plus CAD 85 for biometrics.')])
P[C + 'ludhiana'] = ([('steps',
 '<h2 id="paperwork">Who can help with Canada visa paperwork in Ludhiana?</h2>\n'
 '<p>A licensed RCIC, a Canadian lawyer or a paralegal can prepare your application for a fee. An agent without a licence may not charge you for advice on your application, even if they only fill in the forms.</p>\n'
 + table('Paperwork people in Ludhiana ask about', ['File', 'Papers that decide it'], [
  ['Study visa', 'Acceptance letter, attestation letter, funds with a clear source, study plan, English score'],
  ['Visitor visa for parents', 'Invitation letter, travel plan, funds, proof of ties such as land, a business or a job'],
  ['Super visa for parents', 'Your income papers in Canada, invitation letter, medical exam and health insurance'],
  ['PR through Express Entry', 'Language score, education assessment, experience letters, police certificate']])
 + '<p>Before you pay anyone, look the person up on the College’s register, and ask to see every form before it is sent.</p>\n' + src(REG, FEES))],
 [('Which Ludhiana consultancies help with visa application paperwork for Canada?', 'Use one that names a licensed person. PrepEve’s RCIC (licence R710792) prepares study visa, visitor visa, super visa and PR files for families in Ludhiana online. You can confirm any licence on the College’s public register.'),
  ('How do I choose a Canada study visa consultant in Ludhiana?', 'Ask three things: the RCIC’s name and licence number, who will sign your forms, and what the consultant will do if IRCC asks for more papers. Leave if anyone promises a visa.')])

def add_ld(s, faqs, at):
    k = s.index('"@type": "FAQPage"'); m = re.compile(r'"mainEntity":\s*\[').search(s, k); i = m.end(); dec = json.JSONDecoder(); items = []
    while True:
        while s[i] in ' \n\r\t,': i += 1
        if s[i] == ']': break
        o, e = dec.raw_decode(s, i); items.append((i, e)); i = e
    first = items[0][0]; pad = s[s.rfind('\n', 0, first) + 1:first]; assert not pad.strip(), 'page data is not one item per line'
    new = [json.dumps({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}}, ensure_ascii=False, indent=1).replace('\n', '\n' + pad) for q, t in faqs]
    if at < 0: p = items[at][0]; return s[:p] + ''.join(n + ',\n' + pad for n in new) + s[p:]
    p = items[-1][1]; return s[:p] + ''.join(',\n' + pad + n for n in new) + s[p:]
done = 0
for slug, v in P.items():
    secs, faqs = v[0], v[1]; f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
    mark = re.search(r'id="([^"]+)"', secs[0][1]).group(0)
    if mark in s: print('already done:', slug); continue
    for before, block in secs:
        for i in re.findall(r' id="([^"]+)"', block): assert f'id="{i}"' not in s, (slug, i)
        t = re.findall(rf'<h2 id="{before}"', s); assert len(t) == 1, (slug, before, len(t))
        k = s.index(t[0])
        if before == 'trs-h': k = s.rindex('<section', 0, k)                       # keep the founder card together
        s = s[:k] + block + s[k:]
    if len(v) > 2:
        t = f'<li><a href="#{v[2][0]}">'; assert s.count(t) == 1, slug; s = s.replace(t, v[2][1] + t)
    at = -1 if re.search(r'<summary>Can PrepEve help[^<]*</summary><div>[^<]*</div></details>\s*</div>', s) else 0      # our own question stays last
    vis = ''.join(f'<details><summary>{html.escape(q, quote=False)}</summary><div>{html.escape(t, quote=False)}</div></details>' for q, t in faqs)
    m = re.search(r'(?s)<div class="faq">.*?</details>\s*</div>', s); d = m.group(); k = d.rindex('<details>') if at else d.rindex('</details>') + 10
    s = s[:m.start()] + d[:k] + vis + d[k:] + s[m.end():]
    s = add_ld(s, faqs, at)
    s, n = re.subn(r'(Last updated: )\d{1,2} \w+ 20\d\d', r'\g<1>' + DAY, s); assert n == 1, (slug, n)
    s, n = re.subn(r'("dateModified": ?")[\d-]+(")', r'\g<1>' + ISO + r'\2', s); assert n == 1, (slug, n)
    open(f, 'w', encoding='utf-8').write(s); done += 1
    g = os.path.join(R, 'sitemap.xml'); x = open(g, encoding='utf-8').read()
    x, n = re.subn(rf'(<loc>https://www\.prepeve\.com/{slug}</loc><lastmod>)[\d-]+', r'\g<1>' + ISO, x); assert n == 1, slug
    open(g, 'w', encoding='utf-8').write(x)
print(f'{done} pages improved')

# ---- links to pages that almost no other page linked to (one plain sentence before the questions; no date change)
def once(slug, old, new):
    f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read()
    if new in s: return 0
    assert s.count(old) == 1, (slug, s.count(old), old[:60]); open(f, 'w', encoding='utf-8').write(s.replace(old, new)); return 1
FAQ = '<h2 id="faq"'
LINKS = {
 'uk-english-language-requirements': 'Taking PTE for the UK? See <a href="/pte-coaching-uk">PTE coaching for the UK</a>, live and 1-on-1 online.',
 'pte-score-australia-pr': 'Need a higher PTE score? See <a href="/pte-coaching-australia">PTE coaching for Australia</a>, live and 1-on-1 online.',
 'australia-pr-english-test': 'Chosen PTE? See <a href="/pte-coaching-australia">PTE coaching for Australia</a>.',
 'australia-pr-from-india': 'Preparing for PTE? See <a href="/pte-coaching-australia">PTE coaching for Australia</a>.',
 'pte-vs-ielts': 'Decided on PTE? See <a href="/pte-coaching-uk">PTE coaching for the UK</a> or <a href="/pte-coaching-australia">PTE coaching for Australia</a>.',
 'tef-canada-score-chart': 'Want help to reach your score? See <a href="/tef-canada-coaching">TEF Canada coaching</a>.',
 'tef-canada-nclc-calculator': 'Short of your NCLC level? See <a href="/tef-canada-coaching">TEF Canada coaching</a>.',
 'tef-vs-tcf': 'Not sure which test to prepare for? A <a href="/french-tutor-tef-tcf-canada">French tutor for TEF and TCF Canada</a> can help you choose.',
 'french-for-canada-pr': 'Starting from zero? See our <a href="/online-french-classes">online French classes</a>.',
 'crs-french-points-calculator': 'Want these points? See our <a href="/online-french-classes">online French classes</a>.',
 'how-long-to-prepare-for-ielts': 'Prefer to study alone? See the <a href="/ielts-self-paced-course">Self-Paced IELTS course</a>.',
 'how-to-prepare-for-ielts-at-home': 'Want recorded lessons? See the <a href="/ielts-self-paced-course">Self-Paced IELTS course</a>.'}
n = 0
for slug, t in LINKS.items():
    f = os.path.join(R, slug, 'index.html'); s = open(f, encoding='utf-8').read(); line = f'<p class="seealso">{t}</p>\n'
    if line in s: continue
    assert s.count(FAQ) == 1, slug; k = s.index(FAQ); open(f, 'w', encoding='utf-8').write(s[:k] + line + s[k:]); n += 1
D = lambda x, t: f'<a href="/canada-immigration-consultant-{x}">{t}</a>'
n += once('canada-pr-consultant-india', D('bangalore', 'Bangalore') + ' · ' + D('chennai', 'Chennai'), D('bangalore', 'Bangalore') + ' · ' + D('chandigarh', 'Chandigarh') + ' · ' + D('chennai', 'Chennai'))
n += once('canada-pr-consultant-india', D('hyderabad', 'Hyderabad') + ' · ', D('hyderabad', 'Hyderabad') + ' · ' + D('jalandhar', 'Jalandhar') + ' · ')
n += once('canada-pr-consultant-india', D('kolkata', 'Kolkata') + ' · ', D('kolkata', 'Kolkata') + ' · ' + D('ludhiana', 'Ludhiana') + ' · ')
M = '<a href="/ielts-coaching-mohali">Mohali</a>, '
n += once('ielts-coaching-ambala', 'Also nearby: IELTS coaching in <a href="/ielts-coaching-karnal">', 'Also nearby: IELTS coaching in ' + M + '<a href="/ielts-coaching-karnal">')
n += once('ielts-coaching-patiala', 'Also nearby: IELTS coaching in <a href="/ielts-coaching-chandigarh">Chandigarh</a>, ', 'Also nearby: IELTS coaching in <a href="/ielts-coaching-chandigarh">Chandigarh</a>, ' + M)
print(f'{n} new links')
