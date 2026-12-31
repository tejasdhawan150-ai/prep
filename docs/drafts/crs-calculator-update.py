#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD, not published. CRS calculator page: maximums under the current rules, high-wage jobs, transferability and additional points tables, example scores, CELPIP and PTE help, newest cut-offs.
The calculator itself, title, H1 and description do not change. Usage: python3 -I crs-calculator-update.py <site>"""
import html, json, os, re, sys
R = sys.argv[1]; DAY, ISO = '1 January 2027', '2027-01-01'
f = os.path.join(R, 'crs-calculator/index.html'); s = open(f, encoding='utf-8').read(); assert 'id="examples"' not in s, 'already applied'
CA = 'https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/check-score'
def ext(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def once(a, b, k=1):
    global s; assert s.count(a) == k, (a[:80], s.count(a), k); s = s.replace(a, b)
def table(cap, head, rows):
    return f'<div class="tbl-wrap"><table class="cmp"><caption>{cap}</caption><thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>' + \
        ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows) + '</tbody></table></div>'

# official tool link in the note under the result
once("Confirm your score with IRCC's own tool before you create your profile.</p>", f"Confirm your score with {ext(CA + '.html', 'IRCC&#x27;s own tool')} before you create your profile.</p>")

# 1. other tests, and example scores
A = '''<h2 id="other-tests">Can I use CELPIP, PTE Core, TEF or TCF scores?</h2><p>Yes. Under “I will enter”, choose CLB levels. The CRS works on your CLB level, not on the test you took.</p><ul><li><strong>CELPIP General:</strong> your CELPIP level is your CLB level. CELPIP 9 is CLB 9.</li><li><strong>PTE Core:</strong> change each score with the <a href="/pte-core-clb-calculator">PTE Core to CLB calculator</a> first.</li><li><strong>TEF Canada or TCF Canada:</strong> find your NCLC with the <a href="/tef-canada-nclc-calculator">TEF calculator</a> or the <a href="/tcf-canada-nclc-calculator">TCF calculator</a>, then use the French boxes.</li></ul>'''
A += '<h2 id="examples">CRS score examples</h2><p>These scores come from the calculator above, under the rules in force since 3 November 2026. Each person is single and has 3 years of skilled work outside Canada.</p>' + \
    table('Example CRS scores for single applicants', ('Profile', 'CRS score'), (
        ('Age 29, bachelor’s degree, IELTS 6.0 in every skill (CLB 7)', '336'), ('Age 29, bachelor’s degree, IELTS 8777 (CLB 9)', '429'), ('Age 29, bachelor’s degree, CLB 9, 1 year of skilled work in Canada', '482'),
        ('Age 29, bachelor’s degree, CLB 9, 1 year in Canada in a high-wage job (1.5 times level)', '522'), ('Age 29, bachelor’s degree, CLB 9, French at NCLC 7', '491'), ('Age 35, master’s degree, IELTS 8777 (CLB 9)', '436'))) + \
    '<p>Going from CLB 7 to CLB 9 adds 93 points to the first profile, with nothing else changed. See <a href="/ielts-8777-canada-pr">what IELTS 8777 means for Canada PR</a>.</p>'
once('<h2 id="how">How the CRS score is made up</h2>', A + '<h2 id="how">How the CRS score is made up</h2>')

# 2. maximums under the current rules
m = re.search(r'<h2 id="how">.*?</h2>(<div class="tbl-wrap">.*?</div><p>The maximums above are for the rules in force until 2 November 2026\. A provincial nomination still adds 600 points\.</p>)', s, re.S); assert m
s = s.replace(m.group(1), table('Most points you can get in each part, since 3 November 2026', ('Part', 'Single', 'With spouse'), (
    ('Age', '110', '100'), ('Education', '150', '140'), ('First language (English here)', '136', '128'), ('Second language (French here)', '24', '22'), ('Canadian work experience or job offer', '150', '140'),
    ('Spouse or partner factors', '–', '40'), ('Skill transferability', '100', '100'), ('Additional points', '600', '600'))) +
    f'<p>Before 3 November 2026, Canadian work experience gave at most 80 points (70 with a spouse). Source: {ext(CA + "/crs-criteria.html", "IRCC, CRS criteria")}.</p>')

# 3. wage levels as a table, and jobs people ask about
once('<p>IRCC publishes the list of high-wage occupations and the level of each. Choose', table('Extra points by wage level', ('Median wage of the job', 'Canadian work, 12 months or more', 'Job offer'), (
    ('2 times the average or more', '+70', '100'), ('1.5 to under 2 times', '+40', '70'), ('1.3 to under 1.5 times', '+20', '50'))) +
    f'<p><strong>Which jobs are high-wage?</strong> The {ext(CA + "/high-wage.html", "IRCC high-wage list")} includes software engineers (NOC 21231), registered nurses (31301), financial managers (10010), civil, mechanical and electrical engineers (21300, 21301, 21310) and family doctors (31102). Check the level of your job there. Not sure of your code? See <a href="/noc-code-canada">how to find your NOC code</a>.</p><p>Choose')

# 4. the two tables that were missing
T = '<h2 id="transfer">Skill transferability points</h2><p>These points reward two strengths together, for example a degree and good English. Education gives up to 50, foreign work up to 50, and the whole part up to 100.</p>' + \
    table('Skill transferability points', ('What you have', 'CLB 7 or 8, or 1 year in Canada', 'CLB 9 or more, or 2 years in Canada'), (
        ('One credential of 1 year or more', '13', '25'), ('Two or more credentials, a master’s or a PhD', '25', '50'), ('1 or 2 years of foreign work', '13', '25'), ('3 or more years of foreign work', '25', '50'))) + \
    '<p>A trade certificate gives 25 points with CLB 5 or 6, and 50 with CLB 7 or more. All four skills must reach the level.</p>' + \
    '<h2 id="additional">Additional points</h2>' + table('Additional CRS points', ('What you have', 'Points'), (
        ('Provincial nomination', '600'), ('French at NCLC 7 or more in all four skills, with English at CLB 5 or more', '50'), ('French at NCLC 7 or more, with English at CLB 4 or lower', '25'),
        ('Study in Canada, credential of 3 years or more', '30'), ('Study in Canada, credential of 1 or 2 years', '15'), ('Brother or sister in Canada who is a citizen or PR', '15')))
once('<h2 id="draws">What score do I need for an invitation?</h2>', T + '<h2 id="draws">What score do I need for an invitation?</h2>')

# 5. newest cut-offs
once('The latest cut-offs at our check on 23 December 2026 were 424 in a French-language round, 476 for trades, 477 for transport, 547 for STEM, 550 for the Canadian Experience Class and 688 for provincial nominees.',
     f'The latest cut-offs at our check on {DAY} were 424 in a French-language round, 476 for trades, 477 for transport, 518 for researchers with Canadian work experience, 547 for STEM, 550 for the Canadian Experience Class and 688 for provincial nominees.')
once('At our check on 23 December 2026, the latest were 424 for French, 476 for trades, 477 for transport, 547 for STEM and 550 for the Canadian Experience Class.',
     f'At our check on {DAY}, the latest were 424 for French, 476 for trades, 477 for transport, 518 for researchers with Canadian work experience, 547 for STEM and 550 for the Canadian Experience Class.', 2)

# 6. questions, on the page and in the page data
Q = (('Is this the new CRS calculator?', 'Yes. It uses the rules in force since 3 November 2026, with up to 150 points for Canadian work experience or a job offer in a high-wage occupation. You can switch to the old rules to compare.'),
     ('Can I use my CELPIP score in this CRS calculator?', 'Yes. Choose CLB levels and enter your CELPIP level for each skill. A CELPIP level is the same as the CLB level, so CELPIP 9 is CLB 9.'),
     ('Is software engineer a high-wage occupation for Express Entry?', 'Yes. Software engineers and designers (NOC 21231) are on the IRCC high-wage list. The points depend on the wage level that IRCC gives the job, so check the level on the list.'))
i = s.index('<div class="faq">', s.index('<h2 id="faq">')); j = s.index('</details></div>', i) + len('</details>')
s = s[:j] + ''.join(f'<details><summary>{q}</summary><div>{a}</div></details>' for q, a in Q) + s[j:]
def ld(m):
    d = json.loads(m.group(2)); g = [n for n in d.get('@graph', [d]) if n.get('@type') == 'FAQPage']
    if not g: return m.group()
    g[0]['mainEntity'] += [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in Q]
    return m.group(1) + '\n' + json.dumps(d, ensure_ascii=False, indent=1) + '\n' + m.group(3)
s = re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)', ld, s, flags=re.S)
s, n = re.subn(r'Last updated: \d+ \w+ \d{4}', f'Last updated: {DAY}', s); assert n == 1
s, n = re.subn(r'"dateModified": "[^"]*"', f'"dateModified": "{ISO}"', s); assert n == 1
open(f, 'w', encoding='utf-8').write(s)
p = os.path.join(R, 'sitemap.xml'); x = open(p, encoding='utf-8').read()
x, n = re.subn(r'(/crs-calculator</loc><lastmod>)[\d-]+', rf'\g<1>{ISO}', x); assert n == 1; open(p, 'w', encoding='utf-8').write(x); print('CRS calculator page updated')
