#!/usr/bin/env python3
"""PUBLISHED 1 January 2027 (PR 388), do not run again. HELD, not published. Low-view pages, part C: 21 Canada immigration and French score guides.
Adds the answers people search for and the pages did not give: one or two sections, new FAQs (visible list and page data), official source lines.
Titles, H1, descriptions, forms, prices and existing wording are not touched. Safe to run twice.
Usage: python3 -I low-pages-c.py <site>"""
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

P['noc-code-canada'] = ([('why',
 '<h2 id="common">NOC codes for common jobs</h2>\n'
 '<p>These are the NOC 2021 codes and TEER categories for 19 common jobs. Use the table to find a starting point, then read the main duties for that code. The duties must match your work, not just the job title.</p>\n'
 + table('NOC 2021 codes and TEER for common jobs', ['Job', 'NOC code', 'TEER'], [
  ['Software engineers and designers', '21231', '1'], ['Software developers and programmers', '21232', '1'], ['Information systems specialists', '21222', '1'],
  ['Cybersecurity specialists', '21220', '1'], ['Civil engineers', '21300', '1'], ['Mechanical engineers', '21301', '1'],
  ['Financial auditors and accountants', '11100', '1'], ['Accounting technicians and bookkeepers', '12200', '2'], ['Human resources professionals', '11200', '1'],
  ['Administrative assistants', '13110', '3'], ['Registered nurses', '31301', '1'], ['Licensed practical nurses', '32101', '2'],
  ['Nurse aides and patient service associates', '33102', '3'], ['Elementary school teachers', '41221', '1'], ['Early childhood educators', '42202', '2'],
  ['Food service supervisors', '62020', '2'], ['Cooks', '63200', '3'], ['Carpenters', '72310', '2'], ['Transport truck drivers', '73300', '3']])
 + '<p>All 19 are TEER 1, 2 or 3, so they count as skilled work for Express Entry. Only some of them are on a category list: see <a href="/express-entry-category-based-draws">which jobs are in each Express Entry category</a>.</p>\n'
 '<h2 id="noc-2026">Is there a new NOC 2026?</h2>\n'
 '<p>Yes, but keep using your NOC 2021 code for now. Statistics Canada and Employment and Social Development Canada (ESDC) released NOC 2026 on 4 December 2026. ESDC does not expect to use it in its programs before fall 2027, and we have not found a date for IRCC to switch. Some job titles, duties and codes change in the new version, so check your code again if you apply later.</p>\n'
 + src(('https://www.statcan.gc.ca/en/subjects/standard/noc/2026/v1.0/notice-release', 'Statistics Canada, NOC 2026 release'), (IRCC + 'immigrate-canada/find-national-occupation-code.html', 'IRCC, Find your NOC')))],
 [('What is a TEER code number?', 'There is no separate TEER code. Your TEER category is the second digit of your 5-digit NOC code. For example, 21231 (software engineers) is TEER 1 and 63200 (cooks) is TEER 3.'),
  ('What is the NOC code for a software engineer?', 'Software engineers and designers are NOC 21231, TEER 1. If you mainly write and test code, 21232 (software developers and programmers) may match your duties better. Compare the main duties of both before you choose.'),
  ('Should I use NOC 2021 or NOC 2026 for Express Entry?', 'NOC 2021. NOC 2026 was released on 4 December 2026, but we have not found a date for IRCC to start using it.')])

P['express-entry-category-based-draws'] = ([('latest',
 '<h2 id="occupations">Which jobs are in each category?</h2>\n'
 '<p>Each occupation category has its own list of NOC 2021 codes, and only the codes on that list count. These are examples from IRCC’s lists, not the full lists.</p>\n'
 + table('Examples of eligible occupations in each category (NOC 2021)', ['Category', 'Examples on IRCC’s list'], [
  ['Healthcare and social services', 'Registered nurses (31301), licensed practical nurses (32101), nurse aides (33102), pharmacists (31120), dentists (31110), physiotherapists (31202)'],
  ['STEM', 'Civil engineers (21300), mechanical engineers (21301), cybersecurity specialists (21220), civil engineering technologists (22300), insurance agents and brokers (63100)'],
  ['Trades', 'Electricians (72200), plumbers (72300), carpenters (72310), welders (72106), machinists (72100)'],
  ['Education', 'Elementary school teachers (41221), early childhood educators (42202), teacher assistants (43100)'],
  ['Transport', 'Air pilots (72600), aircraft mechanics (72404), automotive service technicians (72410)']])
 + '<p>Two jobs surprise many people. <b>Software engineers (21231)</b> were on the older STEM list, but we did not find them on the current one. <b>Cooks (63200)</b> were on an older trades list, and we did not find them on the current one either. Lists change, so check IRCC’s page for your code. People in these jobs can still be invited in other rounds, such as a Canadian Experience Class round. Not sure of your code? Start with our <a href="/noc-code-canada">NOC code guide</a>.</p>\n'
 + src((IRCC + 'immigrate-canada/express-entry/rounds-invitations/category-based-selection.html', 'IRCC, category-based selection and the full occupation lists')))],
 [('Are software engineers in the STEM category?', 'Not on the current list we found. Software engineers (NOC 21231) were on the older STEM list. The current list includes jobs such as civil engineers, mechanical engineers and cybersecurity specialists. IRCC can change it, so check the official list for your code.'),
  ('Is a CEC draw a category-based draw?', 'No. A Canadian Experience Class (CEC) round is a program round: it invites people who qualify for that program, whatever their occupation category. The latest one in 2026 was on 9 December, with a cut-off of 550.')])

P['express-entry-changes-november-2026'] = ([('next',
 '<h2 id="since">What has happened since 3 November 2026?</h2>\n'
 '<p>The new points are in force, and rounds have started again. The last round under the old points was on 28 October 2026, and the first round after the change was on 23 November 2026.</p>\n'
 + table('Express Entry cut-offs before and after the change', ['Round type', 'Last round before', 'First round after'], [
  ['Provincial Nominee Program', '761 (26 October)', '673 (23 November)'], ['French-language proficiency', '407 (27 October)', '401 (25 November)'], ['Canadian Experience Class', '519 (15 October)', '550 (9 December)']])
 + '<p>The Canadian Experience Class cut-off was 31 points higher. The new factor gives points for work in Canada, so many people in that program can now score more. One round is not a trend, and cut-offs also depend on how many people IRCC invites. See every round in our <a href="/express-entry-draws">latest Express Entry draws</a>.</p>\n'
 '<h3 id="high-wage">Which jobs are on the high-wage list?</h3>\n'
 '<p>IRCC’s list includes software engineers (NOC 21231), software developers (21232), civil engineers (21300), mechanical engineers (21301), registered nurses (31301), family doctors (31102) and secondary school teachers (41220). Each job has a level, and the level decides your points. Find your <a href="/noc-code-canada">NOC code</a> first, then look it up on IRCC’s list.</p>\n'
 + src((IRCC + 'immigrate-canada/express-entry/check-score/high-wage.html', 'IRCC, high-wage occupations'), (IRCC + 'immigrate-canada/express-entry/changes.html', 'IRCC, 2026 changes to Express Entry')))],
 [('Did CRS cut-offs go up after 3 November 2026?', 'For the Canadian Experience Class, yes: 519 on 15 October and 550 on 9 December 2026. The first French round after the change was slightly lower (401, from 407), and so was the first provincial nominee round (673, from 761).'),
  ('Is software engineer a high-wage occupation for Express Entry?', 'Yes. Software engineers and designers (NOC 21231) are on IRCC’s high-wage list. You earn the extra points only for at least 12 months of that work in Canada, or for a job offer in Canada in that occupation.')])

P['canada-visitor-visa-india'] = ([('refusal',
 '<h2 id="price">Canada visa price in Indian rupees</h2>\n'
 f'<p>A Canada tourist visa costs CAD 185 for one adult, about {rs(185)}: CAD 100 for the visa and CAD 85 for biometrics. There is no separate price for a 5-year or 10-year visa. IRCC charges the same fee for a single-entry and a multiple-entry visa, and the officer decides how long yours is valid.</p>\n'
 + table('IRCC fees for a Canada visitor visa from India', ['Who is applying', 'Visa + biometrics (CAD)', 'About, in rupees'], [
  ['One adult', '100 + 85 = 185', rs(185)], ['A couple applying together', '200 + 170 = 370', rs(370)], ['A family of 5 or more', '500 + 170 = 670', rs(670)], ['One adult with valid biometrics', '100', rs(100)]])
 + f'<p>We used ₹{RATE} for one Canadian dollar (December 2026), so your bank’s rate will change the rupee figure. The visa centre charges extra for optional services such as courier and SMS. IRCC’s fee is not returned if the visa is refused.</p>\n'
 + src(('https://ircc.canada.ca/english/information/fees/fees.asp', 'IRCC fee list'), ('https://ircc.canada.ca/english/helpcentre/answer.asp?qnum=417', 'IRCC, single-entry and multiple-entry visas')))],
 [('What is the price of a 5-year Canada visa from India?', f'There is no separate 5-year price. Every visitor visa costs CAD 100, plus CAD 85 for biometrics, about {rs(185)} in total. An officer decides how long the visa is valid: up to 10 years, or until your passport or biometrics expire.'),
  ('Is a Canada tourist visa the same as a visitor visa?', 'Yes. Tourist visa, visit visa and visitor visa are everyday names for the same document. IRCC calls it a visitor visa or temporary resident visa.')])

P['super-visa-canada'] = ([('documents',
 '<h3 id="income-2026">Can your parents’ own income count?</h3>\n'
 '<p>Yes, since 31 March 2026. There are now two ways to meet the income rule:</p>\n'
 + ul('You, with a co-signer if you have one, meet the full amount in <b>either of the last two tax years</b>.',
      'You meet <b>at least 75%</b> of the amount in the tax year before you apply, and your parents’ income covers the rest.')
 + '<p>Household size counts you, your spouse or partner, your dependent children, the parents you are inviting, and anyone you still support under an earlier sponsorship or super visa.</p>\n'
 + src((IRCC + 'visit-canada/parent-grandparent-super-visa/forms-documents/host-financial-support.html', 'IRCC, proof of financial support and the current income table'))),
 ('vs-visitor',
 '<h2 id="cost">How much does a super visa cost from India?</h2>\n'
 f'<p>IRCC’s fees are CAD 185 for one parent, about {rs(185)}, and CAD 370 for both parents applying together, about {rs(370)}. The medical insurance and the medical exam cost extra, and you pay the insurer and the doctor directly.</p>\n'
 + table('Super visa costs from India', ['Cost', 'One parent', 'Both parents'], [
  ['Super visa fee', 'CAD 100', 'CAD 200'], ['Biometrics', 'CAD 85', 'CAD 170 (family maximum)'], ['Total to IRCC', f'CAD 185 (about {rs(185)})', f'CAD 370 (about {rs(370)})'],
  ['Medical insurance, 1 year', 'Set by the insurer', 'Set by the insurer'], ['Medical exam', 'Set by the doctor', 'Set by the doctor']])
 + f'<p>Rupee figures use ₹{RATE} for one Canadian dollar (December 2026).</p>\n'
 '<h2 id="ontario">Applying from Brampton, Mississauga or Toronto</h2>\n'
 '<p>The rules are the same wherever you live in Canada, and the work is shared. You prepare the invitation letter, proof of income and insurance in Canada. Your parents give biometrics and take the medical exam in India. Our consultant helps families online, so you do not need to visit an office.</p>\n')],
 [('Can my parents’ income count for the super visa?', 'Yes, since 31 March 2026. If you earned at least 75% of the required amount in the tax year before you apply, your parents’ own income can cover the rest.'),
  ('Can my parents take the medical exam before applying for a super visa?', 'Yes. IRCC calls it an upfront medical exam. Your parents book directly with a panel physician, then upload the form the doctor gives them (IMM 1017B) with the application.')])

P['pnp-canada'] = ([('language',
 '<h2 id="certificate">How to get a provincial nomination certificate</h2>\n'
 '<p>The province or territory gives you the certificate after it approves your application to its program. IRCC does not issue it. The steps depend on the type of stream:</p>\n'
 + ol('<b>Apply to the province.</b> Send an expression of interest or a full application, whichever the stream asks for.',
      '<b>Express Entry stream:</b> the province confirms your nomination online and you see it in your Express Entry account. You have 30 days to accept it.',
      '<b>After you accept,</b> you get 600 points and a confirmation letter (PDF) in your account. The province also sends a paper certificate.',
      '<b>Base stream:</b> there is no Express Entry step. You use your nomination to apply to IRCC for PR through the regular process.')
 + '<p>A “notification of interest” from a province is not a nomination. It only means the province has seen your profile.</p>\n'
 + src((IRCC + 'immigrate-canada/provincial-nominees/express-entry/get-confirm-nomination.html', 'IRCC, get or confirm a nomination'))),
 ('india',
 '<h3 id="language-table">Minimum language level in five provinces</h3>\n'
 + table('Minimum language level for a main worker stream in each province', ['Province', 'Main worker stream', 'Minimum'], [
  ['<a href="/ontario-pnp-oinp">Ontario</a>', 'OINP job offer streams', 'CLB 6 for TEER 0 to 3 (CLB 5 for some jobs); CLB 4 for TEER 4 and 5'],
  ['<a href="/bc-pnp">British Columbia</a>', 'Skilled Worker', 'CLB 4 for TEER 2 to 5'],
  ['<a href="/alberta-pnp-aaip">Alberta</a>', 'Alberta Opportunity Stream', 'CLB 5 for TEER 0 to 3 (CLB 7 for nurse aides); CLB 4 for TEER 4 and 5'],
  ['<a href="/saskatchewan-pnp-sinp">Saskatchewan</a>', 'Employment Offer', 'CLB 4'],
  ['<a href="/manitoba-pnp-mpnp">Manitoba</a>', 'Skilled Worker', 'CLB 4 for TEER 4 and 5; no test if you already work in Manitoba in TEER 0 to 3']])
 + '<p>A minimum only lets you apply. For an Express Entry stream you must also meet the federal program’s level, such as CLB 7 for the Federal Skilled Worker Program.</p>\n')],
 [('How do I get a provincial nomination certificate?', 'Apply to a province’s nominee program and be approved. For an Express Entry stream, you then accept the nomination in your account within 30 days, get a confirmation letter there, and the province sends a paper certificate.'),
  ('Is CELPIP accepted for the PNP?', 'Yes in British Columbia, Saskatchewan and Manitoba, which all list CELPIP-General. They also accept IELTS General Training and PTE Core. Check the list for your own province before you book.')])

P['bc-pnp'] = ([('steps',
 '<h3 id="december">Earlier draws in December 2026</h3>\n'
 '<p>Between 3 and 17 December, the childcare and construction scores fell from 90 to 87, and the health care score stayed at 72.</p>\n'
 + table('BC PNP draws on 3 and 10 December 2026', ['Date and draw', 'Minimum score', 'Invitations'], [
  ['3 December: Health care', '72', '46'], ['3 December: Childcare', '90', '165'], ['3 December: Construction trades', '90', '147'],
  ['10 December: High economic impact, by points', '123', '395'], ['10 December: High economic impact, by wage', 'No score: wage of CAD 47 an hour and CAD 92,000 a year', '332']])
 + src(('https://www.welcomebc.ca/immigrate-to-b-c/about-the-bc-provincial-nominee-program/invitations-to-apply', 'WelcomeBC, invitations to apply'))),
 ('other-provinces',
 '<h3 id="celpip">Is CELPIP accepted for the BC PNP?</h3>\n'
 '<p>Yes. BC accepts CELPIP-General, IELTS General Training, PTE Core, TEF Canada and TCF Canada. For a job in TEER 2, 3, 4 or 5 you need at least CLB 4 in all four skills:</p>\n'
 + table('Scores for CLB 4', ['Skill', 'CELPIP-General', 'IELTS General Training'], [['Listening', '4', '4.5'], ['Reading', '4', '3.5'], ['Writing', '4', '4.0'], ['Speaking', '4', '4.0']])
 + ul('For a TEER 0 or 1 job, you need a result at registration only if you claim language points.', 'Language is worth up to 40 points in your registration score, so aim above the minimum.',
      'BC does not accept CELPIP-General LS, IELTS Academic or an IELTS One Skill Retake.', 'Your result is valid for two years from the date it was issued.')
 + src(('https://www.welcomebc.ca/immigrate-to-b-c/bc-pnp-si-program-guide-pdf', 'BC PNP Skills Immigration Program Guide')))],
 [('Is CELPIP accepted for the BC PNP?', 'Yes. BC accepts CELPIP-General, but not CELPIP-General LS. For a job in TEER 2, 3, 4 or 5 you need at least 4 in each skill, which is CLB 4.'),
  ('What are the requirements for the BC PNP Health Authority stream?', 'You need a regular, indeterminate, full-time job offer in an eligible health occupation from a BC public health authority. Physicians, nurse practitioners and midwives who are not direct employees may also qualify, with the right support and licence. You apply directly, without registering.')])

P['manitoba-pnp-mpnp'] = ([('steps',
 '<h3 id="draw-287">Update: draw #287 on 31 December 2026</h3>\n'
 '<p>After our 23 December check, Manitoba held one more draw. Draw #287 sent 76 letters, and only to people the province had invited directly or who were covered by the temporary public policy.</p>\n'
 + table('Manitoba draw #287: who got the letters', ['Group', 'Letters'], [['Temporary public policy', '47'], ['Regional communities', '10'], ['Employer services', '9'], ['Francophone community', '6'], ['Ethnocultural communities', '4']])
 + src(('https://immigratemanitoba.com/2026/12/expression-of-interest-draw-287/', 'Manitoba, draw #287'))),
 ('other-provinces',
 '<h3 id="celpip">Is CELPIP accepted for the Manitoba PNP?</h3>\n'
 '<p>Yes. Manitoba lists CELPIP-General as an approved test, along with IELTS General, PTE Core and French tests. Your test must be no more than two years old on the day you submit. How much you need depends on where you work now:</p>\n'
 + ul('<b>Already working in Manitoba in a TEER 0 to 3 job:</b> no test is needed for the MPNP itself.', '<b>TEER 4 or 5 job:</b> at least CLB 4 in English or NCLC 4 in French.',
      '<b>Skilled Worker Overseas:</b> language gives up to 25 of the points, and you need at least 60 points in total. CLB 8 or higher earns the full 20 for your first language, and CLB 5 in a second language adds 5.')
 + src(('https://immigratemanitoba.com/immigrate/policies/language-proficiency/', 'Manitoba, language proficiency'), ('https://immigratemanitoba.com/mpnp/skilled-worker/swo/eligibility/', 'Manitoba, Skilled Worker Overseas eligibility')))],
 [('Is CELPIP accepted for the Manitoba PNP?', 'Yes. Manitoba lists CELPIP-General as an approved test, along with IELTS General, PTE Core and French tests. The test must be no more than two years old when you submit your application.'),
  ('How many points do I need for Skilled Worker Overseas in Manitoba?', 'At least 60 points across five factors: language, age, work experience, education and adaptability. Language is worth up to 25 of them.')])

P['saskatchewan-pnp-sinp'] = ([('steps',
 '<h3 id="caps">2027 caps by sector, and the January intake times</h3>\n'
 '<p>The 25% cap is split between three sectors. For the first intake, each sector has its own opening time:</p>\n'
 + table('SINP capped sectors in 2027', ['Sector', 'Share of 5,500', 'First intake opens'], [
  ['Accommodation and food services', '17% (935)', 'Accommodation: 12 January, 1:30 p.m. Food services: 13 January, 1:30 p.m.'], ['Retail trade', '5% (275)', '12 January, 9:30 a.m.'], ['Trucking', '3% (165)', '12 January, 9:30 a.m.']])
 + '<p>In these sectors, employers can apply only for workers whose work permit has six months or less left. Saskatchewan plans to review the caps in the middle of the year.</p>\n'
 + src(('https://www.saskatchewan.ca/residents/moving-to-saskatchewan/live-in-saskatchewan/by-immigrating/saskatchewan-immigrant-nominee-program/sinp-processing-statistics', 'Saskatchewan, SINP processing statistics'))),
 ('other-provinces',
 '<h3 id="celpip">Is CELPIP accepted for the SINP?</h3>\n'
 '<p>Yes. For the Employment Offer category, CLB 4 means 4 in every skill in CELPIP-General. Saskatchewan’s language page also lists IELTS (Listening 4.5, Reading 3.5, Writing 4.0, Speaking 4.0) and PTE Core. Your result must be less than two years old when you apply. Some employers and licensing bodies ask for more than CLB 4.</p>\n'
 + src(('https://www.saskatchewan.ca/residents/moving-to-saskatchewan/live-in-saskatchewan/by-immigrating/saskatchewan-immigrant-nominee-program/language-requirements-for-sinp', 'Saskatchewan, language requirements for SINP')))],
 [('Is CELPIP accepted for the Saskatchewan PNP?', 'Yes. The Employment Offer category needs CLB 4, which is 4 in each skill in CELPIP-General. The result must be less than two years old when you apply.'),
  ('How many 2027 SINP nominations can go to food, retail and trucking?', 'Up to 25% of the 5,500 nominations, or 1,375: 17% for accommodation and food services, 5% for retail trade and 3% for trucking.')])

P['spousal-sponsorship-canada'] = ([('sponsor',
 '<h2 id="which">Which Canada spouse visa do you need?</h2>\n'
 '<p>It depends on your status in Canada and where your husband, wife or partner lives now. “Spouse visa” is an everyday name: IRCC has several routes.</p>\n'
 + table('Spouse visa routes by situation', ['Your situation', 'Route to look at'], [
  ['You are a citizen or PR, and your spouse lives in India', 'Sponsorship for PR in the Family Class. Your spouse can also apply for a <a href="/canada-visitor-visa-india">visitor visa</a> to see you while you wait.'],
  ['You are a citizen or PR, and your spouse lives with you in Canada', 'Sponsorship in the Spouse or Common-Law Partner in Canada Class, with an open work permit application once you have the acknowledgement of receipt'],
  ['You have a work permit', 'Spouse open work permit, if your job and permit meet the rules'],
  ['You have a study permit', 'Spouse open work permit, for some programs only'],
  ['You are applying through Express Entry', 'Include your spouse in your own PR application'],
  ['You are engaged, not married', 'No fiancé visa. You can be sponsored after you marry, or as common-law partners after 12 months of living together']])
 + '<p>One warning for couples already together in Canada: if your spouse leaves before the PR decision and cannot come back in, you may have to start again with an overseas application.</p>\n'
 + src((IRCC + 'immigrate-canada/family-sponsorship/spouse-partner-children/who-you-can-sponsor.html', 'IRCC, who you can sponsor'), (IRCC + 'application/application-forms-guides/guide-5289-sponsor-your-spouse-common-law-partner-conjugal-partner-dependent-child-complete-guide.html', 'IRCC sponsorship guide 5289')))],
 [('Can I sponsor my fiancé to Canada?', 'Not as a fiancé. Canada has no fiancé visa. You can sponsor your partner after you marry, or as a common-law partner after you have lived together for at least 12 months in a row.'),
  ('Can my wife or husband visit me while the sponsorship is in process?', 'Yes, they can apply for a visitor visa while they wait for the PR decision. An officer decides that application separately, so a visa is not certain.')])

P['police-clearance-certificate-canada-pr'] = ([('timing',
 '<h2 id="from-canada">Indian PCC from Canada: how to apply</h2>\n'
 '<p>If you hold an Indian passport and live in Canada, you apply through BLS, the agency that takes applications for the Indian consulates. The consulate in Toronto says it no longer accepts PCC applications itself and has no emergency service.</p>\n'
 + ol('Fill in the PCC form on the Indian government’s passport portal for applicants abroad. You cannot correct it by hand later, so check it against your passport.',
      'Choose the High Commission or consulate that covers the place where you live in Canada.',
      'Collect your documents: current passport, self-attested copies of its first two and last two pages, proof of your Canadian address, your Canadian status document (PR card, work permit or study permit) and a 2 x 2 inch photo.',
      'Submit the file to BLS and keep the receipt.')
 + '<p>Toronto says it can take 8 weeks, so start early if you have an Express Entry deadline. If your name or other details have changed, you must renew the passport first. The checklist can differ between consulates, so use the one for your area.</p>\n'
 + src(('https://www.cgitoronto.gov.in/page/police-clearance/', 'Consulate General of India, Toronto'), ('https://cgivancouver.gov.in/pages/NjIz', 'Consulate General of India, Vancouver')))],
 [('How do I get an Indian PCC if I live in Canada?', 'Fill in the form on the Indian government’s passport portal, then submit it to BLS with your passport, address proof and Canadian status document. Use the consulate that covers the place where you live.'),
  ('How long does an Indian PCC take from Canada?', 'The Indian consulate in Toronto says it may take 8 weeks, and it has no emergency service. Keep your receipt: it is proof that you applied if IRCC’s deadline is close.')])

P['canada-study-permit-india'] = ([('sds',
 '<h3 id="celpip-pte">Is CELPIP or PTE accepted for a Canada study permit?</h3>\n'
 '<p>Your school decides, because IRCC does not set one test or one score for every student. The answer changes when you apply for a work permit after graduation:</p>\n'
 + table('Who decides which English test you need', ['Stage', 'Who sets the rule', 'What to do'], [
  ['Admission', 'Your college or university', 'Check the tests and scores on its admission page. Ask in writing if you want to use PTE Academic or CELPIP.'],
  ['<a href="/pgwp-canada">Post-graduation work permit</a>', 'IRCC', 'CELPIP-General, IELTS General Training or PTE Core, or TEF Canada or TCF Canada for French. IELTS Academic does not count here.']])
 + src((IRCC + 'study-canada/study-permit/prepare.html', 'IRCC, prepare to study in Canada'), (IRCC + 'study-canada/work/after-graduation/get-documents.html', 'IRCC, documents for the post-graduation work permit'))),
 ('work',
 '<h2 id="fees">Canada study permit fees in Indian rupees</h2>\n'
 f'<p>You pay IRCC CAD 235 in total, about {rs(235)}. People also call this the embassy fee, but you pay it online to IRCC.</p>\n'
 + table('Study permit fees and living funds', ['What', 'CAD', 'About, in rupees'], [
  ['Study permit', '150', rs(150)], ['Biometrics', '85', rs(85)], ['Total fees', '235', rs(235)], ['Living funds to show for one year, one person outside Quebec', '23,448', '₹15 lakh']])
 + f'<p>The living funds are money you show, not a fee. Tuition and travel are extra. We used ₹{RATE} for one Canadian dollar (December 2026).</p>\n'
 + src(('https://ircc.canada.ca/english/information/fees/fees.asp', 'IRCC fee list')))],
 [('What is the Canada student visa fee in Indian rupees?', f'About {rs(235)}: CAD 150 for the study permit (about {rs(150)}) and CAD 85 for biometrics (about {rs(85)}), at ₹{RATE} for one Canadian dollar.'),
  ('How much PTE score is required for a Canada student visa?', 'There is no single PTE score for every student. Your college or university sets the test and the score it accepts, so check the admission page of your program.')])

P['canada-visa-refusal'] = ([('options',
 '<h2 id="codes">What do 179(b), 216(1)(b) and 200(1)(b) mean in a refusal letter?</h2>\n'
 '<p>They are sections of Canada’s immigration regulations, and all three say the same thing: you did not satisfy the officer that you would leave Canada at the end of your stay. The section number shows which application was refused.</p>\n'
 + table('Sections you may see in a refusal letter', ['Section', 'What it means', 'What to work on'], [
  ['R179(b)', 'Visitor visa: the officer was not satisfied you would leave Canada in time', 'Job, business, family and property in India, and a clear reason for the trip'],
  ['R216(1)(b)', 'Study permit: the same doubt about leaving', 'A study plan that fits your background, and your plans after the course'],
  ['R200(1)(b)', 'Work permit: the same doubt about leaving', 'Ties to India, and past visas you followed correctly'],
  ['R220', 'Study permit: not enough money available without working in Canada', 'Tuition, living and travel funds, with proof of where the money came from'],
  ['R200(3)(a)', 'Work permit: the officer doubts you can do the job', 'Experience letters, training, and language results if the job needs them'],
  ['A40(1)(a)', 'Misrepresentation: false or missing facts', 'Get licensed advice before you reply or reapply']], fit=False)
 + '<p>“R” means the Immigration and Refugee Protection Regulations, and “A” means the Act. The section tells you the topic of the refusal. The officer’s notes tell you the reason.</p>\n'
 + src(('https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-227/section-179.html', 'Section 179'), ('https://laws-lois.justice.gc.ca/eng/regulations/sor-2002-227/section-216.html', 'Section 216'), ('https://laws-lois.justice.gc.ca/eng/regulations/sor-2002-227/fulltext.html', 'Full regulations')))],
 [('What does R179(b) mean in a Canada visa refusal?', 'It is the section of Canada’s immigration regulations about leaving Canada on time. A visitor visa refused under R179(b) means the officer was not satisfied that you would leave at the end of your stay.')])

P['study-in-canada-to-pr'] = ([('cec',
 '<h2 id="pgwp-time">PGWP to PR: will your permit last long enough?</h2>\n'
 '<p>You need at least 12 months of skilled work, so the length of your PGWP matters. A short program can leave you with less than a year:</p>\n'
 + table('Program length, PGWP length and time for PR', ['Your program', 'PGWP you may get', 'Enough for 1 year of work?'], [
  ['Under 8 months', 'None', 'No'], ['8 months to under 1 year', 'Up to the length of the program', 'No, not with this permit alone'], ['1 year to under 2 years', 'Up to the length of the program', 'Just enough, if you find skilled work quickly'],
  ['2 years or more', 'Up to 3 years', 'Yes, with time to improve your score'], ['Master’s of at least 8 months', 'Up to 3 years', 'Yes, with time to improve your score']])
 + ul('Apply for the PGWP within 180 days of your school giving you your final marks.', 'Your permit cannot run past your passport’s expiry date, so renew the passport first.',
      'Take your language test before you finish your first year of work. You can then create your Express Entry profile as soon as you qualify.')
 + '<p>See the full <a href="/pgwp-canada">PGWP rules and fees</a>.</p>\n'
 + src((IRCC + 'study-canada/work/after-graduation/about.html', 'IRCC, about the post-graduation work permit')))],
 [('How do I go from a PGWP to PR?', 'Work for at least one year in a skilled job (TEER 0, 1, 2 or 3) on your PGWP, take an approved language test, create an Express Entry profile for the Canadian Experience Class, and apply within 60 days if you are invited.'),
  ('Is CELPIP accepted for a PGWP and for PR?', 'Yes. IRCC accepts CELPIP-General for both the PGWP and Express Entry. One result can work for both if it is still less than 2 years old when you apply.')])

P['increase-crs-score-ielts-french'] = ([('example',
 '<h2 id="other">What else can raise your CRS score?</h2>\n'
 '<p>Language is the part you can study for, but these also add points. A provincial nomination adds the most:</p>\n'
 + table('CRS points outside language', ['What you have', 'Points', 'Good to know'], [
  ['<a href="/pnp-canada">Provincial nomination</a>', '600', 'Only through a stream linked to Express Entry'],
  ['Job offer in a high-wage occupation', '50, 70 or 100', '<a href="/express-entry-changes-november-2026">Since 3 November 2026</a>. Other job offers add 0'],
  ['Study in Canada, 3 years or more', '30', '15 for a one- or two-year program'],
  ['Brother or sister in Canada', '15', 'They must be a citizen or permanent resident']])
 + '<p>You get points for a job offer or for work in Canada, whichever is higher, not for both. If you are applying from India with none of these, language is where your points will come from.</p>\n'
 + src((IRCC + 'immigrate-canada/express-entry/check-score/crs-criteria.html', 'IRCC, CRS criteria')))],
 [('Does a brother or sister in Canada add CRS points?', 'Yes, 15 points, if your brother or sister is a Canadian citizen or permanent resident and lives in Canada.'),
  ('Does a job offer add CRS points?', 'Only in an eligible high-wage occupation: 50, 70 or 100 points since 3 November 2026. Other job offers add no points.')])

P['crs-french-points-calculator'] = ([('trs-h',
 '<h2 id="table">French CRS points at each NCLC level</h2>\n'
 '<p>French at NCLC 7 in all four skills adds 62 points for a single applicant with English at CLB 5 or higher. Below NCLC 7 it adds very little, because the bonus starts at NCLC 7.</p>\n'
 + table('CRS points French adds, with English at CLB 5 or higher', ['French level in all four skills', 'Second language + bonus', 'Total'], [
  ['NCLC 4 or lower', '0 + 0', '0'], ['NCLC 5 or 6', '4 + 0', '4'], ['NCLC 7 or 8', '12 + 50', '62'], ['NCLC 9 or higher', '24 + 50', '74 (72 with a spouse)']])
 + '<p>For example, a score of 370 becomes 432 with NCLC 7. For comparison, French-language rounds in 2026 had cut-offs from 382 to 435. See the <a href="/express-entry-french-draws">French draw results</a>, and what <a href="/tcf-canada-nclc-calculator">TCF Canada scores</a> give NCLC 7.</p>\n'
 + src((IRCC + 'immigrate-canada/express-entry/check-score/crs-criteria.html', 'IRCC, CRS criteria')))],
 [('How many CRS points does CLB 5 in French give?', 'Four points in total: 1 for each skill at NCLC 5 or 6, as your second official language. The 50-point French bonus starts at NCLC 7 in all four skills.'),
  ('What CRS score do I need for a French draw?', 'It changes every round. In 2026, French-language rounds had cut-offs from 382 to 435, and the latest, on 16 December 2026, was 424.')])

P['tef-canada-score-chart'] = ([('which',
 '<h2 id="programs">Minimum TEF Canada score for each program</h2>\n'
 '<p>The lowest TEF score you need depends on the program. These are the minimums when French is your main test language:</p>\n'
 + table('Minimum TEF Canada scores by Express Entry program', ['Program', 'French level', 'TEF Canada score'], [
  ['Federal Skilled Worker', 'NCLC 7 in every skill', 'L 249, R 207, W 310, S 310'],
  ['Canadian Experience Class, TEER 0 or 1 job', 'NCLC 7 in every skill', 'L 249, R 207, W 310, S 310'],
  ['Canadian Experience Class, TEER 2 or 3 job', 'NCLC 5 in every skill', 'L 181, R 151, W 226, S 226'],
  ['Federal Skilled Trades', 'NCLC 5 in Listening and Speaking, NCLC 4 in Reading and Writing', 'L 181, R 121, W 181, S 226']])
 + '<p>L is Listening, R is Reading, W is Writing and S is Speaking.</p>\n'
 '<h3 id="out-of">What is TEF Canada scored out of?</h3>\n'
 '<p>On the scale IRCC uses for Express Entry, the highest scores are 360 in Listening, 300 in Reading, and 450 each in Writing and Speaking. So 248 out of 300 in Reading is NCLC 9, and 349 out of 450 in Writing is NCLC 8. NCLC 4, the lowest level Express Entry uses, starts at 145 in Listening, 121 in Reading, and 181 in Writing and Speaking.</p>\n'
 + src((IRCC + 'immigrate-canada/express-entry/documents/language-test.html', 'IRCC, Express Entry language test results')))],
 [('What TEF Canada score is CLB 5 in French?', 'CLB 5 in French is called NCLC 5. It needs 181 to 216 in Listening, 151 to 180 in Reading, and 226 to 270 in Writing and Speaking, using the Équivalence ancien score.'),
  ('What is the maximum score in TEF Canada?', 'On the scale IRCC uses for Express Entry: 360 in Listening, 300 in Reading, 450 in Writing and 450 in Speaking.')])

P['tef-canada-nclc-calculator'] = ([('validity',
 '<h2 id="practice">Can a practice test tell you your NCLC level?</h2>\n'
 '<p>It can give you an estimate, not a result. We have not found an official chart that turns the number of correct answers into an NCLC level, so treat any practice score as a guide. To make the estimate more useful:</p>\n'
 + ul('<b>Practise at the real length.</b> TEF Canada has 40 Listening questions in 40 minutes and 40 Reading questions in 60 minutes. In Listening, you hear each recording once.',
      '<b>Take more than one test.</b> Look at your lowest result, not your best one.',
      '<b>Have your Writing and Speaking marked.</b> An app can check answers, but these two skills need feedback on what you wrote and said.',
      '<b>Leave a margin.</b> If your practice level is only just NCLC 7, keep preparing before you book.')
 + '<p>Our <a href="/french-mock-test">free French practice tests</a> give an estimated NCLC level for each skill. For the marks behind each level, see the <a href="/tef-canada-score-chart">TEF Canada score chart</a>.</p>\n'
 + src(('https://www.lefrancaisdesaffaires.fr/en/candidate/test-evaluation-francais/tef-canada/examination/', 'Le français des affaires, TEF Canada test format')))],
 [('How can I estimate my NCLC level from TEF practice?', 'Take full-length, timed practice tests, have your Writing and Speaking marked, and use your lowest result as your guide. Any practice level is an estimate: only your official TEF Canada result counts.'),
  ('What NCLC level is 248 out of 300 in TEF Canada Reading?', 'NCLC 9. In Reading, 248 to 262 is NCLC 9, 233 to 247 is NCLC 8 and 207 to 232 is NCLC 7.')])

P['tcf-canada-nclc-calculator'] = ([('points',
 '<h2 id="lower">TCF Canada scores for NCLC 4, 5 and 6</h2>\n'
 '<p>NCLC 5 in TCF Canada starts at 369 in Listening, 375 in Reading and 6 out of 20 in Writing and Speaking.</p>\n'
 + table('TCF Canada scores below NCLC 7 (IRCC, Express Entry)', ['NCLC', 'Listening', 'Reading', 'Writing and Speaking'], [
  ['NCLC 6', '398–457', '406–452', '7–9'], ['NCLC 5', '369–397', '375–405', '6'], ['NCLC 4', '331–368', '342–374', '4–5']])
 + '<p>These levels do not earn the French bonus, but they still have a use:</p>\n'
 + ul('<b>NCLC 5 in Listening and Speaking</b> is the level for a <a href="/francophone-mobility-program">Francophone Mobility work permit</a>.',
      '<b>NCLC 5 in every skill</b> is the minimum for the Canadian Experience Class with a TEER 2 or 3 job.', '<b>NCLC 5 or 6</b> adds 1 CRS point for each skill as a second language.')
 + src((IRCC + 'immigrate-canada/express-entry/documents/language-test.html', 'IRCC, Express Entry language test results')))],
 [('What TCF Canada score is NCLC 5?', 'Listening 369–397, Reading 375–405, Writing 6 and Speaking 6.'),
  ('What TCF score do I need for Canada PR?', 'NCLC 7 in every skill if French is your main language for the Federal Skilled Worker Program: at least 458 in Listening, 453 in Reading, and 10 in Writing and Speaking. The same level earns the French bonus.')])

P['tef-vs-tcf'] = ([('choose-tef',
 '<h2 id="numbers">TEF Canada vs TCF Canada in numbers</h2>\n'
 '<p>The two tests are almost the same length. The clearest differences are in Writing, with two tasks or three, and in how the scores look.</p>\n'
 + table('Questions, time and NCLC 7 scores', ['', 'TEF Canada', 'TCF Canada'], [
  ['Listening', '40 questions, 40 minutes', '39 questions, 35 minutes'], ['Reading', '40 questions, 60 minutes', '39 questions, 60 minutes'], ['Writing', '2 tasks, 60 minutes', '3 tasks, 60 minutes'],
  ['Speaking', '2 tasks, 15 minutes', '3 tasks, 12 minutes'], ['Total time', '2 hours 55 minutes', '2 hours 47 minutes'],
  ['NCLC 7 in Listening', '249 out of 360', '458 out of 699'], ['NCLC 7 in Reading', '207 out of 300', '453 out of 699'], ['NCLC 7 in Writing and Speaking', '310 out of 450', '10 out of 20'],
  ['Results', '1 to 10 business days after the test', 'Within 15 working days of the papers reaching France']])
 + '<p>TEF scores here are the “Équivalence ancien score”, which is the one IRCC uses for Express Entry. Check your own scores with the <a href="/tef-canada-nclc-calculator">TEF calculator</a> or the <a href="/tcf-canada-nclc-calculator">TCF calculator</a>.</p>\n'
 + src(('https://www.lefrancaisdesaffaires.fr/en/candidate/test-evaluation-francais/tef-canada/examination/', 'Le français des affaires, TEF Canada test format'), ('https://www.lefrancaisdesaffaires.fr/en/candidate/test-evaluation-francais/tef-canada/results/', 'TEF Canada results'), ('https://www.france-education-international.fr/en/test/tcf-canada?langue=en', 'France Éducation international, TCF Canada')))],
 [('How long are TEF Canada and TCF Canada?', 'TEF Canada takes 2 hours 55 minutes and TCF Canada takes 2 hours 47 minutes. Both test Listening, Reading, Writing and Speaking.'),
  ('Which gives results faster, TEF Canada or TCF Canada?', 'Usually TEF Canada. Its organiser says results come 1 to 10 business days after the test. For TCF Canada, results go to your test centre within 15 working days of the papers being received in France.')],
 ('choose-tef', '<li><a href="#numbers">TEF Canada vs TCF Canada in numbers</a></li>'))

P['francophone-mobility-program'] = ([('pr',
 '<h2 id="cost">What does it cost, and can your family come?</h2>\n'
 '<p>You pay CAD 240: CAD 155 for the work permit and CAD 85 for biometrics. Your employer pays the CAD 230 compliance fee, and that is not your cost.</p>\n'
 + table('Francophone Mobility fees', ['Fee', 'Who pays', 'Amount'], [['Employer compliance fee', 'Employer', 'CAD 230'], ['Work permit', 'You', 'CAD 155'], ['Biometrics', 'You', 'CAD 85']])
 + '<p><b>Your spouse or partner</b> may be able to apply for an open work permit if your job contract is for six months or more and they meet IRCC’s rules for family members. An open work permit has an extra CAD 100 fee. The French test fee is separate: see <a href="/tef-tcf-canada-exam-fee">TEF and TCF Canada fees</a>.</p>\n'
 '<p>You need the job offer before you can apply. PrepEve teaches the French you need. We do not find jobs or employers.</p>\n'
 + src((IRCC + 'work-canada/special-instructions/francophone-mobility.html', 'IRCC, Francophone Mobility work permit'), (IRCC + 'work-canada/special-instructions/spouses-dependent-children/eligibility.html', 'IRCC, open work permits for family members')))],
 [('How much does a Francophone Mobility work permit cost?', 'CAD 240 for you: CAD 155 for the work permit and CAD 85 for biometrics. Your employer separately pays a CAD 230 compliance fee.'),
  ('Can my spouse work in Canada if I have a Francophone Mobility permit?', 'Your spouse or common-law partner may be able to apply for an open work permit if your job contract is for six months or more. IRCC checks each family member separately.')],
 ('pr', '<li><a href="#cost">Fees and family</a></li>'))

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
