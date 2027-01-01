"""HELD preview (1 January 2027): new pages /ielts-coaching-dubai and /ielts-coaching-abu-dhabi.
Built from the live UAE page (same design, trainers, course boxes, AED prices, scorecards and form), with each city's
own opening, test venues, fees, areas, study plan, questions and cover. Also adds links from five pages, sitemap, llms.txt.
Run: python3 -I uae-city-pages.py <site root>. Running it twice changes nothing."""
import html, json, os, re, shutil, sys
R = sys.argv[1].rstrip('/'); HERE = os.path.dirname(os.path.abspath(__file__)); U = 'https://www.prepeve.com/'
rd = lambda p: open(f'{R}/{p}', encoding='utf8').read()
def wr(p, s):
    os.makedirs(os.path.dirname(f'{R}/{p}'), exist_ok=True); open(f'{R}/{p}', 'w', encoding='utf8').write(s)
def tbl(cap, head, rows):
    h = '<thead><tr>' + ''.join(f'<th scope="col">{x}</th>' for x in head) + '</tr></thead>'
    b = '\n'.join('<tr><th scope="row">' + r[0] + '</th>' + ''.join(f'<td>{x}</td>' for x in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tbl-wrap"><table class="cmp"><caption>{cap}</caption>{h}<tbody>\n{b}\n</tbody></table></div>'
ul = lambda xs: '<ul>\n' + '\n'.join(f'<li>{x}</li>' for x in xs) + '\n</ul>'
fd = lambda i, t, b: f'<details class="fd"><summary><h2 id="{i}">{t}</h2></summary><div class="fd-b">{b}</div></details>'
EXT = 'target="_blank" rel="noopener"'
IDP_D = f'<a href="https://ielts.idp.com/uae/test-dates/dubai" {EXT}>IDP Dubai</a>'
IDP_A = f'<a href="https://ielts.org/test-centres/idp-ielts-abu-dhabi" {EXT}>IDP Abu Dhabi on ielts.org</a>'
FINDER = lambda c: f'<a href="https://ielts.org/test-centres?country=are&amp;city={c}&amp;expanded=false" {EXT}>the official IELTS test centre finder</a>'
BC = f'<a href="https://www.britishcouncil.ae/en/exam/ielts/book-test" {EXT}>British Council UAE</a>'
FEES = [('IELTS on computer, Academic or General Training', 'AED 1,590'), ('IELTS with Writing on paper (IDP)', 'AED 1,750'),
        ('IELTS for UKVI on computer', 'AED 1,680'), ('One Skill Retake', 'About AED 1,000')]
COURSES = [('Live Coaching', '22 hours, live 1-on-1, over up to 2 months', 'AED 899'), ('Exam Booster', '10 hours, live 1-on-1, before your exam', 'AED 449'),
           ('Self-Paced', '30 recorded lectures, for 6 months', 'AED 219')]
ASK = [('How many students are in my class?', 'One. Every live class is 1-on-1.'), ('Who marks my essays, and how many?', 'A trainer. Unlimited essays in Live Coaching.'),
       ('Is Speaking practice with a person?', 'Yes, 1-on-1 mocks with a trainer.'), ('How many teaching hours do I get for the price?', '22 hours for AED 899.'),
       ('Is the IELTS test fee included?', 'No. You pay it to IDP or the British Council.'), ('Can I try a class before I pay?', 'Yes. The first class is free.')]

C = {
'dubai': dict(
  name='Dubai', title='IELTS Coaching in Dubai: Live 1-on-1 Classes Online', h1='IELTS Coaching in Dubai: Live Online, 1-on-1',
  desc='Live 1-on-1 IELTS coaching you join from home in Dubai, at times that fit your work. Every essay marked, AED 899 for 22 hours. First class free.',
  ans='PrepEve gives live 1-on-1 IELTS coaching to people in Dubai, online and in Dubai time. Live Coaching is 22 hours of classes over up to 2 months for AED 899. A trainer marks every essay, runs your speaking mocks and gives you 15+ practice mock tests. The first class is free.',
  lead='Where to take the test, what it costs and how to fit your preparation around a Dubai work week.',
  facts=[('Classes', 'Live online, 1-on-1, in Dubai time'), ('Course fees', 'Live Coaching AED 899, Exam Booster AED 449, Self-Paced AED 219'), ('IELTS test fee in Dubai', 'AED 1,590 on computer (January 2027)'),
         ('Who runs the test', 'IDP and the British Council'), ('Test days', 'IDP lists computer tests every day in Dubai'), ('Results', 'Usually 1 to 5 days on computer (IDP)'), ('Class times', 'Morning, evening or night, any day'), ('First class', 'Free')],
  secs=lambda: [
   fd('venues', 'Where can you take IELTS in Dubai?', '<p>You can take IELTS in Dubai with IDP or the British Council. Both give the same test with the same marking, so choose the venue and date that suit you.</p>'
     + tbl('IELTS venues in Dubai by area', ['Area', 'Venue'], [
        ('Dubai Internet City', 'IDP main centre, The One Tower, 7th floor, Sheikh Zayed Road. Joined to Dubai Internet City metro station (Red Line).'),
        ('Oud Metha', 'British Council Dubai, Tariq Bin Ziyad Street, behind Dubai TV.'),
        ('Dubai Knowledge Park', 'British Council venue at Regent Middle East, Block 4, Al Sufouh.'),
        ('Business Bay', 'British Council venue at Educate Learn Develop, Regal Tower, near Business Bay metro station.'),
        ('Al Twar 1', 'British Council venue at Emcan Educational Institute, Union Coop building, near DAFZA metro station.'),
        ('Deira', 'British Council venue at Meccademia Institute, Salah Al Din Street.')])
     + f'<p>Sources: {FINDER("Dubai")} and {IDP_D}, checked 1 January 2027. Venues change, and not every venue runs every test, so check the booking page before you plan your trip.</p>'),
   fd('test-fee', 'How much is the IELTS exam in Dubai?', '<p>The IELTS test on computer costs <strong>AED 1,590</strong> in Dubai with both IDP and the British Council. You pay it to them when you book.</p>'
     + tbl('IELTS test fees in Dubai, checked 1 January 2027', ['Test', 'Fee'], FEES)
     + f'<p>Sources: {IDP_D} and {BC}. Fees change, so confirm when you book. For the steps, see <a href="/how-to-book-ielts-exam">how to book IELTS</a>.</p>'),
   fd('course-fee', 'How much do IELTS classes cost in Dubai?', '<p>PrepEve charges <strong>AED 899</strong> for 22 hours of live 1-on-1 coaching. Classroom courses in Dubai are commonly advertised from about AED 1,200 to AED 3,500, depending on hours and whether classes are private.</p>'
     + tbl('PrepEve IELTS courses for Dubai', ['Course', 'What you get', 'Price'], COURSES)
     + '<div class="mini-cta"><a href="https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%27m%20in%20the%20UAE%20and%20would%20like%20a%20free%20IELTS%20assessment%20class." class="btn c-wa" target="_blank" rel="noopener" data-cta="ielts-coaching-uae-sec1-wa">Book a free assessment on WhatsApp</a></div>'),
   fd('areas', 'IELTS classes in Deira, Bur Dubai, Marina and across Dubai', '<p>You join from wherever you live or work, so the evening drive to a class is gone.</p>' + ul([
        '<strong>Deira, Bur Dubai and Al Karama:</strong> no looking for parking after work. Your class starts when you open your laptop or phone.',
        '<strong>Dubai Marina, JLT and Al Barsha:</strong> take a class before office hours, or later once you are home.',
        '<strong>Business Bay, Downtown and JVC:</strong> a quiet room at home or in the office is all you need.',
        '<strong>Al Nahda, Al Qusais and Sharjah:</strong> if you live in Sharjah and work in Dubai, you skip one more trip on the Sharjah road.',
        '<strong>International City, Silicon Oasis and Academic City:</strong> these areas are further from the metro, so an online class saves the longest trips.'])
     + '<p>Work shifts in a hotel, hospital, shop or at the airport? Send us your roster on WhatsApp and we plan class times around it.</p>'),
   fd('week', 'A sample IELTS study week around a Dubai job', '<p>This is an example for someone with office hours from Monday to Friday. Your trainer plans your own week after the free class.</p>'
     + tbl('Example week, about 7 to 8 hours in total', ['Day', 'What you do'], [
        ('Monday', 'Live class on your weakest skill'), ('Tuesday', 'Write one essay in 40 minutes and send it for marking'), ('Wednesday', 'Live class: go through the marked essay line by line'),
        ('Thursday', 'One timed Reading passage (20 minutes) and Listening practice'), ('Friday', '1-on-1 speaking mock'), ('Saturday', 'One full practice mock test'), ('Sunday', 'Check your mistakes, then rest')])),
   fd('choose', 'How do you choose an IELTS institute in Dubai?', '<p>Ask any institute these six questions before you pay. Our answers are on the right, so you can compare.</p>' + tbl('Six questions to ask an IELTS institute', ['Ask', "PrepEve's answer"], ASK)
     + '<p>A classroom suits you if you like to study with other people and the timetable fits your work. 1-on-1 online classes suit you if your hours change or one skill is holding you back.</p>'),
   fd('which', 'Which IELTS do you need from Dubai?', ul([
        '<strong>Canada PR:</strong> General Training. Most people aim for <a href="/ielts-8777-canada-pr">8777 (CLB 9)</a>: Listening 8.0 and 7.0 in the other three.',
        '<strong>UK work or study visa:</strong> many routes need IELTS for UKVI, which is a separate booking. See <a href="/ielts-coaching-for-uk">IELTS for the UK</a>.',
        '<strong>Australia:</strong> your visa sets a minimum in each skill. See <a href="/ielts-coaching-for-australia">IELTS for Australia</a>.',
        '<strong>University in Dubai or abroad:</strong> Academic. Each university sets its own score, so read the admissions page for your course.',
        '<strong>Nursing abroad:</strong> Academic, usually 7.0 in most skills. See <a href="/ielts-for-nurses">IELTS for nurses</a>.'])),
   fd('canada', 'Using your Dubai IELTS result for Canada PR', '<p>A General Training result from a Dubai venue counts for Express Entry in the same way as one from India. Take the full test, because IRCC does not accept a One Skill Retake. The result must be under two years old when you create your profile and when you apply.</p>'
     '<p>Check your level with the <a href="/ielts-clb-calculator">IELTS to CLB calculator</a>. For the application itself, see <a href="/canada-immigration-consultant-dubai">Canada immigration help in Dubai</a>. Living in the capital? See <a href="/ielts-coaching-abu-dhabi">IELTS coaching in Abu Dhabi</a>, or <a href="/ielts-coaching-uae">IELTS coaching across the UAE</a>.</p>')],
  faq=[('Which is the best online IELTS coaching in Dubai?', 'Look for 1-on-1 classes, a trainer who marks every essay and speaking practice with a person. PrepEve gives you all three in Dubai time: 22 hours of live classes, unlimited essay marking, 1-on-1 speaking mocks and 15+ practice mock tests for AED 899. It is rated 4.7 on Google from 300+ reviews, and the first class is free.'),
       ('How much do IELTS classes cost in Dubai?', 'PrepEve charges AED 899 for Live Coaching (22 hours, 1-on-1), AED 449 for Exam Booster (10 hours) and AED 219 for the Self-Paced course. Classroom courses in Dubai are commonly advertised from about AED 1,200 to AED 3,500. The test fee is separate.'),
       ('How much is the IELTS exam in Dubai in 2027?', 'IELTS on computer costs AED 1,590 with IDP and the British Council, for both Academic and General Training. IELTS for UKVI on computer costs AED 1,680. Fees were checked on 1 January 2027, so confirm the price when you book.'),
       ('Where is the IELTS test centre in Dubai?', 'IDP has its main centre in The One Tower on Sheikh Zayed Road, joined to Dubai Internet City metro station. The British Council is on Tariq Bin Ziyad Street in Oud Metha and also uses other venues, such as Dubai Knowledge Park, Business Bay, Al Twar and Deira. The booking page shows which venues have seats.'),
       ('Do you have IELTS classes in Deira or Bur Dubai?', 'Yes, you can join from Deira, Bur Dubai or any other part of Dubai, because our classes are live online with a trainer. You need a laptop or phone and a quiet place.'),
       ('Can I take IELTS classes after work or at the weekend?', 'Yes. You choose the class times: morning, evening or night, on any day. Dubai is 1 hour 30 minutes behind India, so 7:00 pm in Dubai is 8:30 pm in India.'),
       ('How long does it take to prepare for IELTS?', 'It depends on where you start. Live Coaching gives you 22 hours that you can use over any number of weeks, up to 2 months. If your exam is close, Exam Booster is 10 hours on your 1 or 2 weakest modules.'),
       ('How soon do IELTS results come in Dubai?', 'IDP says computer results usually come in 1 to 5 days.')],
  end='Tell us your target band and an IELTS expert will reply with a plan and class times that suit your work in Dubai, or message a trainer on WhatsApp right away.',
  areas=['Dubai'], alt='IELTS coaching in Dubai - PrepEve',
  llms='- [IELTS Coaching in Dubai](https://www.prepeve.com/ielts-coaching-dubai): live 1-on-1 online IELTS classes in Dubai time, 22 hours for AED 899, first class free; IELTS test venues by area, test fees in AED and a sample study week'),
'abu-dhabi': dict(
  name='Abu Dhabi', title='IELTS Coaching in Abu Dhabi: Live 1-on-1 Online', h1='IELTS Coaching in Abu Dhabi: Live Online, 1-on-1',
  desc='Live 1-on-1 IELTS coaching for Abu Dhabi, Al Ain and Ruwais, planned around your shifts. Every essay marked, AED 899 for 22 hours. First class free.',
  ans='PrepEve gives live 1-on-1 IELTS coaching to people in Abu Dhabi, Al Ain and Al Dhafra, online and in UAE time. You get 22 hours of classes over up to 2 months for AED 899, with every essay marked, 1-on-1 speaking mocks and 15+ practice mock tests. Your first class is free.',
  lead='Test venues in the city and in Al Ain, what you pay, and how to prepare around office hours or a site rotation.',
  facts=[('Classes', 'Live online, 1-on-1, in UAE time'), ('Good for', 'Office staff, shift workers and people on site rotation'), ('Course fees', 'Live Coaching AED 899, Exam Booster AED 449, Self-Paced AED 219'), ('IELTS test fee in Abu Dhabi', 'AED 1,590 on computer (January 2027)'),
         ('Test venues', 'Abu Dhabi city and Al Ain, with IDP and the British Council'), ('Class times', 'You choose the day and the hour'), ('First class', 'Free')],
  secs=lambda: [
   fd('venues', 'Where can you take IELTS in Abu Dhabi and Al Ain?', '<p>IDP and the British Council both run IELTS in Abu Dhabi city and in Al Ain. The test and the marking are the same with either one.</p>'
     + tbl('IELTS venues in Abu Dhabi and Al Ain', ['Area', 'Venue'], [
        ('Airport Road, near the Corniche', 'IDP main centre in the Syscoms College building.'),
        ('Muroor Road', 'IDP venue at Al Bayan International Institute, Al Karama Curtain building.'),
        ('Al Bateen', 'British Council, Villa 16, next to Bateen Healthcare Clinic.'),
        ('Abu Dhabi University', 'British Council venue on the Abu Dhabi campus.'),
        ('Al Ain, city centre', 'IDP venue at Syscoms College, next to Al Ain Mall.'),
        ('Al Ain, Abu Dhabi University', 'British Council venue on the Al Ain campus.')])
     + f'<p>Source: {FINDER("all")}, checked 1 January 2027. Seats and venues change from week to week, so look at the booking page before you decide. If the date you want is full, you can also book a venue in <a href="/ielts-coaching-dubai">Dubai</a>.</p>'),
   fd('test-fee', 'What is the IELTS exam fee in Abu Dhabi?', '<p>IELTS on computer costs <strong>AED 1,590</strong> in Abu Dhabi, for Academic or General Training. The fee goes to IDP or the British Council when you book.</p>'
     + tbl('IELTS test fees in Abu Dhabi, checked 1 January 2027', ['Test', 'Fee'], FEES)
     + f'<p>Sources: {IDP_A} and {BC}. Check the price again when you book. Our guide shows <a href="/how-to-book-ielts-exam">how to book IELTS step by step</a>.</p>'),
   fd('course-fee', 'What does an IELTS course in Abu Dhabi cost?', '<p>With PrepEve, 22 hours of live 1-on-1 classes cost <strong>AED 899</strong>. If your exam is only a few weeks away, 10 hours cost AED 449.</p>'
     + tbl('PrepEve IELTS courses for Abu Dhabi', ['Course', 'What you get', 'Price'], COURSES)
     + '<div class="mini-cta"><a href="https://wa.me/919877714284?text=Hi%20PrepEve%21%20I%27m%20in%20the%20UAE%20and%20would%20like%20a%20free%20IELTS%20assessment%20class." class="btn c-wa" target="_blank" rel="noopener" data-cta="ielts-coaching-uae-sec1-wa">Book a free assessment on WhatsApp</a></div>'),
   fd('rotation', 'IELTS preparation on a site rotation or shift job', '<p>If you work on a rotation in Ruwais, Habshan or offshore, a fixed evening class rarely works. You choose the class times here, so live classes can go into the weeks you are home. Tell us your dates first, because Live Coaching runs for up to 2 months.</p>'
     + tbl('Example plan for a rotation worker', ['Where you are', 'What you do'], [
        ('On site, little free time', 'Watch the recorded IELTS lessons and do one short Listening or Reading task a day'),
        ('On site, better internet', 'Write an essay and send a photo of it on WhatsApp for marking'),
        ('First week home', 'Live classes on your weakest skill, using the marked essays'),
        ('Second week home', '1-on-1 speaking mocks and one full practice mock test'),
        ('Before the exam', 'Timed practice and a last check of repeated mistakes')])
     + '<p>Nurses, security staff and hotel teams on changing shifts can do the same. Send your duty roster and we plan around it.</p>'),
   fd('areas', 'Joining from Khalifa City, Mussafah, Al Reem or Al Ain', ul([
        '<strong>Al Reem Island, Al Zahiyah and Al Khalidiyah:</strong> a class before work or late in the evening, with no drive across the city.',
        '<strong>Khalifa City, MBZ City and Mussafah:</strong> institutes on the island can be a long evening drive from here. Online, you are in class in a minute.',
        '<strong>Yas Island, Al Raha and Al Shahama:</strong> join from home, or from a quiet room at work.',
        '<strong>Al Ain:</strong> about 160 km from the capital. You get the same trainers and the same classes as someone in the city.',
        '<strong>Ruwais and the rest of Al Dhafra:</strong> all you need is a steady internet connection.'])),
   fd('choose', 'How do you compare IELTS institutes in Abu Dhabi?', '<p>These six questions show quickly what you are paying for. Ask them to every institute on your list, and to us.</p>' + tbl('Questions to ask before you join', ['Ask', "PrepEve's answer"], ASK)),
   fd('which', 'General Training or Academic: which one do you book?', '<p>Book the version your visa, university or employer names. If you book the wrong one, you have to pay and sit the test again.</p>' + ul([
        '<strong>General Training:</strong> Canada PR and most work and migration visas. For Canada, most people aim for <a href="/ielts-8777-canada-pr">8777 (CLB 9)</a>.',
        '<strong>Academic:</strong> universities in Abu Dhabi and abroad, and most nursing boards. See <a href="/ielts-for-nurses">IELTS for nurses</a>.',
        '<strong>IELTS for UKVI:</strong> many UK visa routes. See <a href="/ielts-coaching-for-uk">IELTS for the UK</a>.',
        '<strong>Moving to Australia:</strong> check the minimum in each skill first. See <a href="/ielts-coaching-for-australia">IELTS for Australia</a>.'])),
   fd('canada', 'Planning Canada PR from Abu Dhabi?', '<p>Take the full General Training test in Abu Dhabi, Al Ain or Dubai. IRCC accepts the result for Express Entry while it is under two years old, but it does not accept a One Skill Retake.</p>'
     '<p>See your CLB level with the <a href="/ielts-clb-calculator">IELTS to CLB calculator</a> and your points with the <a href="/crs-calculator">CRS calculator</a>. For police certificates and biometrics, see <a href="/canada-immigration-consultant-dubai">Canada immigration help for UAE residents</a>. Living in another emirate? See <a href="/ielts-coaching-uae">IELTS coaching across the UAE</a>.</p>')],
  faq=[('Which is the best IELTS coaching in Abu Dhabi?', 'The best one for you is the one that marks your writing, practises speaking with you 1-on-1 and fits your working hours. PrepEve does this live online: 22 hours of 1-on-1 classes, unlimited essay marking and 15+ practice mock tests for AED 899. Google rating: 4.7 from 300+ reviews. Try the free class first.'),
       ('What is the fee for an IELTS course in Abu Dhabi?', 'At PrepEve, Live Coaching is AED 899 for 22 hours, Exam Booster is AED 449 for 10 hours and the Self-Paced course is AED 219. The IELTS test fee of AED 1,590 is paid separately to IDP or the British Council.'),
       ('Where can I take the IELTS test in Abu Dhabi?', 'IDP runs tests in the Syscoms College building on Airport Road and at Al Bayan International Institute on Muroor Road. The British Council is in Al Bateen and also uses other venues, such as Abu Dhabi University. Both also have venues in Al Ain.'),
       ('Can I join from Al Ain or Ruwais?', 'Yes. Classes are live online, so Al Ain, Ruwais, Madinat Zayed and Abu Dhabi city all get the same 1-on-1 classes with the same trainers.'),
       ('I work on a rotation. Can I still take live classes?', 'Yes. You pick the class times, so we can place them in your weeks at home. Live Coaching runs for up to 2 months from your first class, so share your rotation dates before you start.'),
       ('I live in Abu Dhabi. Can I take IELTS in Dubai?', 'Yes. You can book any IDP or British Council venue in the UAE. The test, the marking and the result are the same.'),
       ('Which IELTS test is right for Canada PR?', 'IELTS General Training. IRCC wants the full test, not a One Skill Retake, and the result must be under two years old when you create your profile and when you apply.'),
       ('My exam is in three weeks. Which course should I join?', 'Exam Booster. It gives you 10 hours of 1-on-1 revision on your 1 or 2 weakest modules, plus marked practice mocks, for AED 449.')],
  end='Tell us your target band and your shift or office hours. An IELTS expert will reply with a plan for Abu Dhabi, or you can message a trainer on WhatsApp right away.',
  areas=['Abu Dhabi', 'Al Ain', 'Ruwais'], alt='IELTS coaching in Abu Dhabi - PrepEve',
  llms='- [IELTS Coaching in Abu Dhabi](https://www.prepeve.com/ielts-coaching-abu-dhabi): live 1-on-1 online IELTS classes for Abu Dhabi, Al Ain and Ruwais, 22 hours for AED 899, first class free; test venues, test fees in AED and a study plan for rotation and shift workers')}

BASE = rd('ielts-coaching-uae/index.html')
def build(slug, c):
    n, old, new = c['name'], 'ielts-coaching-uae', 'ielts-coaching-' + slug; h = BASE; e = html.escape
    # 1. head
    t0 = re.search(r'<title>(.*?)</title>', h).group(1); d0 = re.search(r'name="description" content="([^"]*)"', h).group(1)
    assert h.count(t0) >= 3 and h.count(d0) >= 3
    h = h.replace(t0, e(c['title'])).replace(d0, e(c['desc']))
    # 2. page data
    m = re.search(r'(?s)<script type="application/ld\+json">(.*?)</script>', h); j = json.loads(m.group(1)); G = {x['@type']: x for x in j['@graph']}
    G['WebPage'].update(headline=c['h1'], description=c['desc'], name=c['title'], datePublished='2027-01-01', dateModified='2027-01-01')
    G['BreadcrumbList']['itemListElement'][2]['name'] = 'IELTS coaching in ' + n
    G['Service'].update(name='Online IELTS Coaching in ' + n, areaServed=[{'@type': 'City', 'name': a} for a in c['areas']])
    G['Course'].update(name=f'IELTS Live Coaching for learners in {n}'); G['Course']['audience']['geographicArea'] = {'@type': 'City', 'name': n}
    G['FAQPage']['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in c['faq']]
    h = h.replace(m.group(0), '<script type="application/ld+json">\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n</script>')
    # 3. top of the page
    def sub(p, r, k=1):
        nonlocal h; h, x = re.subn(p, lambda _: r, h, flags=re.S); assert x == k, (p, x)
    sub(r'› IELTS coaching in the UAE</p>', f'› IELTS coaching in {n}</p>')
    sub(r'<h1>.*?</h1>', f'<h1>{c["h1"]}</h1>')
    sub(r'alt="Best IELTS coaching in UAE - PrepEve"', f'alt="{c["alt"]}"')
    sub(r'Join live classes from home in Dubai &amp; Abu Dhabi\.', f'Join live classes from home in {n}.')
    sub(r'<p class="answer">.*?</p>', f'<p class="answer">{c["ans"]}</p>')
    # 4. the city's own part
    a = h.index('<h2 id="lc-h">'); b = h.index('</section>', a)
    kf = '<dl class="keyfacts">' + ''.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in c['facts']) + '</dl>'
    h = h[:a] + f'<h2 id="lc-h">IELTS in {n}: what to know</h2>\n<p>{c["lead"]}</p>\n' + f'<details class="fd"><summary><h2>Quick facts</h2></summary><div class="fd-b">{kf}</div></details>\n' + '\n'.join(re.sub(r'AED (?=\d)', 'AED&nbsp;', x) for x in c['secs']()) + '\n' + h[b:]
    # 5. questions, end
    d = [f'<details><summary>{e(q, False)}</summary><div>{e(x, False)}</div></details>' for q, x in c['faq']]
    a = h.index('<div class="faq">', h.index('<h2 id="faq">')); b = h.index('</section>', a)
    h = h[:a] + '<div class="faq">' + ''.join(d[:6]) + f'<details class="fq-m"><summary>{len(d) - 6} more questions</summary><div class="faq">' + ''.join(d[6:]) + '</div></details></div>\n' + h[b:]
    sub(r'<p>Tell us your target band and an IELTS expert will reply.*?</p>', f'<p>{c["end"]}</p>')
    # 6. names in links and tracking
    a = h.index('<main'); b = h.index('<footer') if '<footer' in h else len(h)
    q = n.replace(' ', '%20')
    h = h.replace('in%20the%20UAE', 'in%20' + q).replace('IELTS%20Coaching%20UAE%20page', f'IELTS%20Coaching%20{q}%20page')
    keep = '<a href="/ielts-coaching-uae">IELTS coaching across the UAE</a>'; assert h.count(keep) == 1
    foot = '<a href="/ielts-coaching-uae" aria-current="page">'; assert h.count(foot) == 1
    h = h.replace(keep, '\x01').replace(foot, '\x02').replace(old, new).replace('\x01', keep).replace('\x02', '<a href="/ielts-coaching-uae">')
    # 7. checks
    body = html.unescape(re.sub(r'<[^>]+>', ' ', h[h.index('<main'):h.index('</main>')]))
    for w in ('batch', 'guarantee', '\u2014', '₹', 'practice-room', 'no centre'): assert w not in body.lower(), w
    ids = re.findall(r'\sid="([^"]+)"', h); assert len(ids) == len(set(ids))
    assert len(c['title']) <= 60 and len(c['desc']) <= 155, (len(c['title']), len(c['desc']))
    wr(f'{new}/index.html', h); shutil.copy(f'{HERE}/uae-cities/{new}-prepeve.jpg', f'{R}/assets/img/{new}-prepeve.jpg')
    print(new, 'title', len(c['title']), 'description', len(c['desc']), 'opening', len(c['ans'].split()), 'words, FAQ', len(d))

for s, c in C.items(): build(s, c)
D, A = '<a href="/ielts-coaching-dubai">', '<a href="/ielts-coaching-abu-dhabi">'
def link(p, a, b):
    h = rd(p)
    if '/ielts-coaching-abu-dhabi' in h: return
    assert h.count(a) == 1, (p, h.count(a)); wr(p, h.replace(a, b)); print('link', p)
link('ielts-coaching-uae/index.html', '<p>Living elsewhere in the Gulf? See ', f'<p>Looking for one city? See {D}IELTS coaching in Dubai</a> or {A}IELTS coaching in Abu Dhabi</a>.</p>\n<p>Living elsewhere in the Gulf? See ')
link('canada-immigration-consultant-dubai/index.html', 'See <a href="/ielts-coaching-uae">IELTS coaching for the UAE</a>', f'See {D}IELTS coaching in Dubai</a>, {A}IELTS coaching in Abu Dhabi</a>')
for p in ('qatar', 'saudi-arabia'): link(f'ielts-coaching-{p}/index.html', 'Also teaching learners in <a href="/ielts-coaching-uae">the UAE</a>,', f'Also teaching learners in <a href="/ielts-coaching-uae">the UAE</a> ({D}Dubai</a>, {A}Abu Dhabi</a>),')
link('ielts-preparation/index.html', '<a href="/ielts-coaching-uae">Dubai, Abu Dhabi &amp; all UAE</a>', f'{D}Dubai</a>, {A}Abu Dhabi</a>, <a href="/ielts-coaching-uae">all UAE</a>')
s = rd('sitemap.xml'); L = re.search(r'\n[^\n]*/ielts-coaching-uae</loc>[^\n]*', s).group(0)
if '/ielts-coaching-dubai<' not in s: wr('sitemap.xml', s.replace(L, L + L.replace('coaching-uae', 'coaching-dubai') + L.replace('coaching-uae', 'coaching-abu-dhabi')))
s = rd('llms.txt'); L = re.search(r'\n- Gulf: \[UAE[^\n]*', s).group(0)
if '/ielts-coaching-dubai' not in s: wr('llms.txt', s.replace(L, L + '\n' + C['dubai']['llms'] + '\n' + C['abu-dhabi']['llms']))
