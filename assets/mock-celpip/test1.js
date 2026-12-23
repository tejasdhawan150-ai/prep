/* PrepEve CELPIP-General Practice Test 1.
   Original content written by PrepEve in the format of the computer-delivered CELPIP-General test.
   It is not official CELPIP material and is not connected to Paragon Testing Enterprises.
   Listening scripts are kept as data (speaker key + text) so that recorded audio can be added later:
   put files named after each section's "clip" (e.g. l1s1.mp3) in the folder set in "audio" and they play instead of browser speech. */
window.PE_TEST = {
id: 'celpip-1',
title: 'PrepEve CELPIP Practice Test 1',
audio: '',            /* e.g. '/assets/mock-celpip/audio/t1/' once recordings exist */

/* ============================ LISTENING ============================ */
/* Real CELPIP-General Listening has 6 parts and 38 questions. This test has Parts 1 to 4 (24 questions). */
listening: {
narrator: { name: 'Narrator', g: 'M' },
parts: [
{
  id: 'L1', title: 'Part 1: Listening to Problem Solving',
  intro: 'Listening Part 1: Listening to Problem Solving. In this part, you will hear a conversation in three sections. You will hear each section only once. After each section, you will answer two or three questions.',
  context: 'Ravi is talking to his neighbour, Ellen, outside their homes on a very cold morning.',
  speakers: { R: { name: 'Ravi', g: 'M' }, E: { name: 'Ellen', g: 'F' } },
  sections: [
  { clip: 'l1s1', script: [
    ['E', 'Ravi, hi! You look frozen. Is everything OK?'],
    ['R', 'Not really. Our furnace stopped working sometime in the night. When we woke up, it was fourteen degrees inside the house. The kids ate breakfast in their winter jackets.'],
    ['E', 'Oh no. And it’s minus thirty this morning. Have you called anyone?'],
    ['R', 'I called the company that installed it. Their emergency line said the earliest they can send a technician is Thursday afternoon. That’s three days from now.'],
    ['E', 'Three days? You can’t wait that long, not in this weather. Did you check the filter? Our furnace stopped once last winter, and it turned out the filter was completely blocked.'],
    ['R', 'I changed the filter in November, so I don’t think that’s it. There’s a little light on the front of the furnace that keeps flashing, though. It shows the number thirty-three.'],
    ['E', 'I have no idea what that means. But my brother-in-law, Tom, repairs heating systems. He isn’t the cheapest, but he’s honest, and he usually answers his phone, even on a Monday morning.'],
    ['R', 'Honestly, right now I don’t care much about the price. I just need the house to be warm before tonight.']
  ], answerSecs: 90, qs: [
    { n: 1, q: 'What did the installation company tell Ravi?', o: ['A technician could come the same afternoon.', 'They no longer repair his type of furnace.', 'Their first available visit is in three days.', 'He should replace the filter himself.'], a: 'C', skill: 'detail', why: 'Ravi says the emergency line told him the earliest visit is Thursday afternoon, “three days from now.”' },
    { n: 2, q: 'Why does Ellen mention the filter?', o: ['A blocked filter once caused the same problem in her home.', 'She wants to sell Ravi a new one.', 'She thinks Ravi forgot to change it.', 'The number on the furnace means the filter is blocked.'], a: 'A', skill: 'infer', why: 'Ellen says her own furnace stopped last winter because the filter was blocked, so she suggests checking it.' },
    { n: 3, q: 'How does Ravi feel about the cost of Tom’s work?', o: ['He thinks it will be too expensive.', 'He wants Ellen to ask for a discount.', 'He will only pay if the repair works.', 'He cares more about getting heat quickly.'], a: 'D', skill: 'attitude', why: 'Ravi says he does not care much about the price; he just needs the house warm before tonight.' }
  ] },
  { clip: 'l1s2', script: [
    ['E', 'Let me text Tom right now. … OK, he’s replied already. He says a thirty-three is usually a problem with the pressure switch, which is a small part, and he could come at four o’clock today.'],
    ['R', 'Four o’clock? That’s great. But I have to pick up my son from hockey practice at four-thirty, on the other side of the city, and my wife is working a late shift at the hospital.'],
    ['E', 'Hmm. Could someone else bring your son home?'],
    ['R', 'Maybe. His friend’s dad, Mike, sometimes drives the boys. But I’d rather not ask him at the last minute again. I already asked him twice last month.'],
    ['E', 'Well, how about this? I’m working from home today. I could let Tom into your house and stay there while he works. You’d just have to leave me a key.'],
    ['R', 'Ellen, would you really do that? It could take a couple of hours.'],
    ['E', 'It’s fine. I’m on video calls most of the afternoon, but I can take them from your kitchen just as easily as from mine. As long as your Wi-Fi works.'],
    ['R', 'It works. The password is on a note on the fridge.']
  ], answerSecs: 90, qs: [
    { n: 4, q: 'What does Tom think is causing the problem?', o: ['a blocked air filter', 'a small part that is not working', 'a leak in the gas line', 'a broken thermostat'], a: 'B', skill: 'detail', why: 'Tom says code 33 is usually the pressure switch, which Ellen describes as “a small part.”' },
    { n: 5, q: 'Why doesn’t Ravi want to ask Mike for help?', o: ['Mike lives on the other side of the city.', 'Mike does not have room in his car.', 'His son and Mike’s son do not get along.', 'He has already asked Mike for favours recently.'], a: 'D', skill: 'infer', why: 'Ravi says he does not want to ask “at the last minute again” because he asked Mike twice last month.' },
    { n: 6, q: 'What does Ellen offer to do?', o: ['wait at Ravi’s house while the repair is done', 'drive Ravi’s son home from hockey', 'lend Ravi her laptop for his calls', 'call the installation company again'], a: 'A', skill: 'detail', why: 'Ellen offers to let Tom in and stay at Ravi’s house while he works, if Ravi leaves her a key.' }
  ] },
  { clip: 'l1s3', script: [
    ['R', 'There’s just one problem. Our dog, Biscuit, gets really nervous with strangers. He’ll bark the whole time Tom is there.'],
    ['E', 'I love Biscuit, but I can’t have him barking through my meetings.'],
    ['R', 'No, of course not. I’ll take him in the car when I go to pick up my son. He loves car rides anyway.'],
    ['E', 'Perfect. What about paying Tom? He’ll probably want to be paid as soon as he’s finished.'],
    ['R', 'I can send him an e-transfer. Actually, can you send me his number? I’ll call him myself on my lunch break to confirm the time and ask roughly how much it will cost.'],
    ['E', 'Good idea. And Ravi, take our small electric heater for tonight, just in case Tom has to order a part.'],
    ['R', 'Thank you so much. I owe you dinner.']
  ], answerSecs: 60, qs: [
    { n: 7, q: 'What will Ravi do with his dog?', o: ['leave it with Ellen', 'keep it in the basement', 'take it with him in the car', 'leave it at a friend’s house'], a: 'C', skill: 'detail', why: 'Ravi says he will take Biscuit in the car when he picks up his son.' },
    { n: 8, q: 'What will Ravi probably do at lunchtime?', o: ['go home to meet Tom', 'phone Tom about the time and the cost', 'send money to Ellen', 'buy an electric heater'], a: 'B', skill: 'infer', why: 'Ravi plans to call Tom on his lunch break “to confirm the time and ask roughly how much it will cost.”' }
  ] }
  ]
},
{
  id: 'L2', title: 'Part 2: Listening to a Daily Life Conversation',
  intro: 'Listening Part 2: Listening to a Daily Life Conversation. You will hear a conversation. You will hear it only once. Then you will answer five questions.',
  context: 'Mei is speaking to Jordan at the front desk of a recreation centre.',
  speakers: { J: { name: 'Jordan', g: 'M' }, M: { name: 'Mei', g: 'F' } },
  sections: [
  { clip: 'l2', script: [
    ['J', 'Good morning, welcome to Riverbend Recreation Centre. How can I help you?'],
    ['M', 'Hi. I’m trying to register my son for swimming lessons, the Saturday morning ones, but the website keeps telling me my account is locked.'],
    ['J', 'Sorry about that. Accounts lock automatically after three wrong passwords. I can unlock it for you, but I’ll need to see some ID with your address on it.'],
    ['M', 'Will my driver’s licence work? We moved here in the summer, so it still has my old address in Regina.'],
    ['J', 'Then I’ll need something else as well, like a utility bill or your lease. City residents pay the lower rate, so we have to check where people live.'],
    ['M', 'I have my electricity bill on my phone. Is that OK?'],
    ['J', 'That’s perfect. … OK, your account is unlocked. Now, which level is your son in?'],
    ['M', 'Level three. He finished level two in Regina in June.'],
    ['J', 'I’m afraid the Saturday morning level three class is full, and there are already eleven names on the waitlist. But there’s space on Sunday afternoons at one-thirty, or on Wednesdays at five.'],
    ['M', 'Wednesday is impossible. I don’t finish work until five-thirty. Sunday could work, but he has a birthday party on the first Sunday.'],
    ['J', 'Missing one class isn’t a problem. And if you put him on the Saturday waitlist as well, we’ll move him automatically if a spot opens up.'],
    ['M', 'Oh, I can do both? Great, let’s do that.'],
    ['J', 'Done. You’ll get a confirmation email within the hour. Please bring his level two report card to the first class, so the instructor can see what he’s already learned.']
  ], answerSecs: 150, qs: [
    { n: 9, q: 'Why couldn’t Mei register online?', o: ['Her account had been locked.', 'The lessons were already full.', 'She lives outside the city.', 'The website was closed for repairs.'], a: 'A', skill: 'detail', why: 'Mei says the website keeps telling her that her account is locked; Jordan explains it locks after three wrong passwords.' },
    { n: 10, q: 'Why does Jordan ask for a second document?', o: ['Mei’s driver’s licence has expired.', 'Her son is registered under another name.', 'The centre needs two pieces of photo ID.', 'Mei’s licence shows a different address.'], a: 'D', skill: 'infer', why: 'Mei’s licence still shows her old address in Regina, so Jordan needs another document that proves she lives in the city.' },
    { n: 11, q: 'Why can’t Mei choose the Wednesday class?', o: ['Her son has hockey on Wednesdays.', 'It is too expensive.', 'It is at the same time as her work.', 'It is for a different level.'], a: 'C', skill: 'detail', why: 'The class is at five o’clock and Mei says she does not finish work until five-thirty.' },
    { n: 12, q: 'What will happen if a Saturday place becomes available?', o: ['Mei will get a phone call.', 'Her son will be moved into it without Mei having to ask.', 'Mei will have to pay a higher rate.', 'Mei must come to the centre to sign a form.'], a: 'B', skill: 'detail', why: 'Jordan says that if a spot opens up, “we’ll move him automatically.”' },
    { n: 13, q: 'What does Jordan ask Mei to bring to the first class?', o: ['her son’s report from his last level', 'proof that her son can swim', 'a copy of her electricity bill', 'the confirmation email'], a: 'A', skill: 'detail', why: 'Jordan asks her to bring the level two report card so the instructor can see what her son has learned.' }
  ] }
  ]
},
{
  id: 'L3', title: 'Part 3: Listening for Information',
  intro: 'Listening Part 3: Listening for Information. You will hear a conversation. You will hear it only once. Then you will answer six questions.',
  context: 'Hamid has come to a food bank to talk to Dana, the volunteer coordinator.',
  speakers: { H: { name: 'Hamid', g: 'M' }, D: { name: 'Dana', g: 'F' } },
  sections: [
  { clip: 'l3', script: [
    ['H', 'Hi, I’m Hamid. I filled in the volunteer form online last week, and someone told me to come in and talk to you.'],
    ['D', 'Welcome, Hamid. I’m Dana, the volunteer coordinator. Thanks for coming in. Before you start, there are a few things every new volunteer needs to know. First, everyone does a ninety-minute orientation. We run it on the first and third Tuesday of every month, in the evening. It covers food safety and how our warehouse works.'],
    ['H', 'OK. Is there a cost for that?'],
    ['D', 'None at all. The only thing that costs money is a police information check, and you only need one if you want to work in our children’s breakfast program. For the warehouse or the delivery team, you don’t need it.'],
    ['H', 'I was hoping to help with deliveries, actually. I have a car.'],
    ['D', 'That’s great. We’re always short of drivers, especially in winter. For driving, we need to see your licence, and you need to have had a full licence for at least two years. While you’re delivering for us, you’re covered by our insurance policy, but your own car insurance still has to be up to date.'],
    ['H', 'I’ve had a licence for six years, but only one of those years here in Ontario. Before that, I drove in Jordan.'],
    ['D', 'That counts. It’s your total driving experience that matters, as long as your Ontario licence is now a full licence.'],
    ['H', 'It is. And how many hours would I need to do? I work shifts, so my schedule changes every week.'],
    ['D', 'We ask for at least four hours a month, and you book your own shifts in our app, up to two weeks ahead. If you can’t make a shift, please cancel at least twenty-four hours before, so we have time to find someone else.'],
    ['H', 'That’s very flexible. One more question. I’m looking for my first job in Canada, in logistics. Would you be able to give me a reference?'],
    ['D', 'Absolutely. Once you’ve done twenty-five hours with us, you can ask any shift supervisor for a reference letter. A lot of our volunteers have used them to find work. And volunteers who have been with us for three months can also take our forklift training, which is free.'],
    ['H', 'That would be really useful for me.'],
    ['D', 'Then let’s get you into next Tuesday’s orientation.']
  ], answerSecs: 180, qs: [
    { n: 14, q: 'What does the orientation include?', o: ['how to use the shift app', 'a driving test', 'food safety', 'forklift training'], a: 'C', skill: 'detail', why: 'Dana says the orientation “covers food safety and how our warehouse works.”' },
    { n: 15, q: 'When is a police information check needed?', o: ['for all new volunteers', 'for volunteers who deliver food', 'after twenty-five hours of volunteering', 'only for the children’s breakfast program'], a: 'D', skill: 'detail', why: 'Dana says you only need the check if you want to work in the children’s breakfast program.' },
    { n: 16, q: 'What does Dana say about insurance?', o: ['Hamid must buy extra insurance.', 'The food bank’s policy covers drivers while they deliver.', 'Volunteers are not insured in winter.', 'Hamid’s own insurance will pay for any accident.'], a: 'B', skill: 'detail', why: 'Dana says, “While you’re delivering for us, you’re covered by our insurance policy.”' },
    { n: 17, q: 'Why can Hamid join the delivery team?', o: ['Dana makes an exception for him.', 'He has had an Ontario licence for two years.', 'His total driving experience is long enough.', 'His car has winter tires.'], a: 'C', skill: 'infer', why: 'Hamid has driven for six years in total, and Dana says “it’s your total driving experience that matters.” He has only one year in Ontario, so option B is wrong.' },
    { n: 18, q: 'What must volunteers do if they cannot come to a shift?', o: ['find someone to replace them', 'phone the coordinator', 'work extra hours the next month', 'cancel at least a day before'], a: 'D', skill: 'detail', why: 'Dana asks volunteers to cancel at least twenty-four hours before. The food bank, not the volunteer, finds someone else.' },
    { n: 19, q: 'How can Hamid get a reference letter?', o: ['by completing twenty-five hours', 'by volunteering for three months', 'by finishing the forklift training', 'by asking for one in the app'], a: 'A', skill: 'detail', why: 'Dana says that after twenty-five hours any shift supervisor can write a reference. Three months is the rule for forklift training.' }
  ] }
  ]
},
{
  id: 'L4', title: 'Part 4: Listening to a News Item',
  intro: 'Listening Part 4: Listening to a News Item. You will hear a news item. You will hear it only once. Then you will answer five questions.',
  context: 'You will hear a local news report.',
  speakers: { N: { name: 'News reader', g: 'F' } },
  sections: [
  { clip: 'l4', script: [
    ['N', 'In local news, people in Millbrook will soon be able to borrow more than books from their public library. Starting on May first, the Millbrook Public Library will lend out electric bicycles for up to one week at a time.'],
    ['N', 'The pilot project will run until the end of September, and it is being paid for by a provincial grant aimed at reducing traffic in small cities. Twenty bikes will be available at the main branch on King Street, and another ten at the new east-end branch, which opens in June.'],
    ['N', 'Library director Paulette Gagnon says the idea came from library users themselves. In a survey last fall, more than six hundred people said they would like to try an e-bike before deciding whether to buy one, but they could not afford to take the risk. “A good e-bike can cost as much as a used car,” Gagnon said. “We want people to find out whether it fits their life first.”'],
    ['N', 'To borrow a bike, residents must be at least eighteen, have a library card, and complete a short online safety course. Helmets and locks will be provided, but borrowers will have to pay for any damage beyond normal wear.'],
    ['N', 'Not everyone is enthusiastic. Some downtown business owners worry that bikes will be left on sidewalks, and one city councillor has questioned whether library staff should be spending their time on bicycles at all. Gagnon says the project will be reviewed in October, and the results will decide whether it continues next year.'],
    ['N', 'In the meantime, the library is looking for volunteers with bike repair experience to help with weekly safety checks. Anyone interested can sign up at the information desk.']
  ], answerSecs: 150, qs: [
    { n: 20, q: 'What is the news item mainly about?', o: ['a new library branch', 'a project that lends e-bikes to residents', 'a plan to build bike lanes', 'a sale of used bicycles'], a: 'B', skill: 'gist', why: 'The whole report is about the library’s pilot project lending electric bikes. The new branch is only a detail.' },
    { n: 21, q: 'Who is paying for the project?', o: ['library members', 'local businesses', 'the city council', 'the province'], a: 'D', skill: 'detail', why: 'The project “is being paid for by a provincial grant.”' },
    { n: 22, q: 'According to Paulette Gagnon, why did people want this service?', o: ['Parking downtown is too expensive.', 'The city’s buses are unreliable.', 'They wanted to try an e-bike before buying one.', 'They needed help repairing their own bikes.'], a: 'C', skill: 'detail', why: 'In the survey, people said they wanted to try an e-bike before deciding whether to buy one.' },
    { n: 23, q: 'What must people do before they borrow a bike?', o: ['take a safety course online', 'pay a deposit', 'buy their own helmet', 'show a driver’s licence'], a: 'A', skill: 'detail', why: 'Borrowers must “complete a short online safety course.” Helmets are provided, and no deposit or licence is mentioned.' },
    { n: 24, q: 'What will happen in October?', o: ['The east-end branch will open.', 'The project will be reviewed.', 'The bikes will be sold to borrowers.', 'Volunteers will start safety checks.'], a: 'B', skill: 'detail', why: 'Gagnon says the project will be reviewed in October. The east-end branch opens in June.' }
  ] }
  ]
}
]
},

/* ============================ READING ============================ */
/* Real CELPIP-General Reading: 4 parts, 38 questions, about 55 to 60 minutes including instructions. All 4 parts are here. */
reading: { parts: [
{
  id: 'R1', title: 'Part 1: Reading Correspondence', mins: 11,
  heading: 'Read the following message.',
  text: '<div class="pm-mail"><p class="pm-mail-h"><b>From:</b> Joanne Fraser<br><b>To:</b> Kavya Menon<br><b>Subject:</b> Your move to Halifax!</p>' +
    '<p>Hi Kavya,</p>' +
    '<p>I was so happy to hear that you finally got the job at the hospital in Halifax. After two years of interviews and exams, you really deserve it! When do you start? I know you said “early spring,” but in Nova Scotia that could mean anything from March to May, depending on the snow.</p>' +
    '<p>Since I’ve lived here for almost ten years, I thought I’d share a few things I wish someone had told me when I arrived. First, don’t sign a lease before you’ve seen the apartment in person. Plenty of places look wonderful in the photos, but the photos don’t show you the steep hill you’ll be walking up every day in February. If you can’t fly out before you start, I’m happy to go and look at places for you and send you videos.</p>' +
    '<p>Second, think carefully about whether you need a car. The buses are fine if you live on the peninsula, close to the hospital, but if you choose one of the cheaper neighbourhoods further out, you’ll probably spend hours every week on buses. Then again, a car isn’t cheap here either. Insurance is higher than you’d expect, and you’ll need winter tires.</p>' +
    '<p>Finally, and most importantly, come and stay with us for your first couple of weeks! Our basement suite has been empty since my mother-in-law moved back to Moncton, and it would be lovely to have you. It has its own entrance and a small kitchen, so you could come and go as you like, whatever your shifts are.</p>' +
    '<p>Let me know your dates as soon as you can. Raj and the kids send their love.</p><p>Hugs,<br>Joanne</p></div>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the message.', items: [
    { n: 1, q: 'Why is Joanne writing to Kavya?', o: ['to invite her to a family party', 'to ask her for advice about a job', 'to congratulate her and offer help with her move', 'to tell her about a job at the hospital'], a: 'C', skill: 'gist', why: 'Joanne congratulates Kavya on the job, then gives advice and offers a place to stay. That is the purpose of the whole message.' },
    { n: 2, q: 'What does Joanne say about “early spring” in Nova Scotia?', o: ['It is difficult to say exactly when it is.', 'It is the best time to move.', 'It is when most hospital jobs start.', 'It is usually warm and dry.'], a: 'A', skill: 'infer', why: 'She says “early spring” could mean anything from March to May depending on the snow, so its timing is hard to predict.' },
    { n: 3, q: 'Why does Joanne advise Kavya to see apartments in person?', o: ['Leases cannot be signed online in Nova Scotia.', 'Landlords in Halifax often ask for large deposits.', 'Rents go up after people arrive.', 'Photos may not show problems with the location.'], a: 'D', skill: 'infer', why: 'Joanne says photos “don’t show you the steep hill,” meaning photos can hide problems with where the apartment is.' },
    { n: 4, q: 'What does Joanne offer to do if Kavya cannot travel before she starts?', o: ['sign a lease for her', 'visit apartments and send her videos', 'lend her a car', 'meet her at the airport'], a: 'B', skill: 'detail', why: 'She writes, “I’m happy to go and look at places for you and send you videos.”' },
    { n: 5, q: 'According to Joanne, what is a disadvantage of the cheaper neighbourhoods?', o: ['They are far from shops.', 'They have no bus service.', 'Car insurance there is higher.', 'Getting to work by bus would take a long time.'], a: 'D', skill: 'detail', why: 'She says that if Kavya lives further out, she will “spend hours every week on buses.” Insurance is high everywhere, not only there.' },
    { n: 6, q: 'Why does Joanne think the basement suite would suit Kavya?', o: ['Its layout would let her keep her own schedule.', 'She could stay there for free for as long as she wants.', 'It is next to the hospital.', 'Joanne’s mother-in-law could help her settle in.'], a: 'A', skill: 'infer', why: 'The suite has its own entrance and kitchen, so Kavya “could come and go as you like, whatever your shifts are.”' }
  ] },
  { type: 'cloze', ins: 'Here is a response to the message. Complete the response by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Dear Joanne,</p><p>Thank you so much for your lovely email! My first shift is on April 7, so I’m planning to arrive on March 31. That gives me a week to [[7]]. I would love to stay in your basement suite for the [[8]], if that’s still all right with you. I’m sure it will be much easier to find an apartment once I’m [[9]].</p><p>I’ve been thinking about what you said about cars. For now, I think I’ll [[10]] and look for a place close to the hospital. I can always buy one later.</p><p>Please give my love to [[11]]. I can’t wait to see you all!</p><p>Kavya</p></div>',
    items: [
    { n: 7, o: ['finish my final exams', 'drive across the country', 'get settled before I start work', 'visit your mother-in-law in Moncton'], a: 'C', skill: 'cloze', why: 'Kavya arrives a week before her first shift, so the week is for settling in. Her exams are already finished.' },
    { n: 8, o: ['whole first year', 'first couple of weeks', 'Easter weekend only', 'next ten years'], a: 'B', skill: 'cloze', why: 'Joanne invited her to stay “for your first couple of weeks.”' },
    { n: 9, o: ['actually there', 'back home again', 'driving my own car', 'living in Moncton'], a: 'A', skill: 'cloze', why: 'Joanne advised seeing apartments in person, so Kavya says it will be easier once she is actually in Halifax.' },
    { n: 10, o: ['buy a car right away', 'buy winter tires first', 'ship my car from home', 'manage without a car'], a: 'D', skill: 'cloze', why: 'She says she can “always buy one later,” so for now she will manage without a car and live near the hospital.' },
    { n: 11, o: ['your mother-in-law', 'the hospital staff', 'Raj and the kids', 'your neighbours'], a: 'C', skill: 'cloze', why: 'Joanne wrote that “Raj and the kids send their love,” so Kavya sends her love back to them.' }
  ] }
  ]
},
{
  id: 'R2', title: 'Part 2: Reading to Apply a Diagram', mins: 9,
  heading: 'Read the following information from a community centre’s summer camp guide.',
  text: '<div class="pm-diag"><p class="pm-diag-t">Cedar Valley Community Centre &middot; Summer Day Camps (July&ndash;August)</p><div class="pm-diag-g">' +
    '<div class="pm-dc"><b>Junior Explorers</b><dl><dt>Ages</dt><dd>4&ndash;7</dd><dt>Hours</dt><dd>9:00 a.m.&ndash;3:00 p.m.</dd><dt>Weekly fee</dt><dd>$175</dd><dt>Lunch</dt><dd>Included</dd></dl><p>Outdoor play in all weather. Bring rain boots.</p></div>' +
    '<div class="pm-dc"><b>Arts in the Park</b><dl><dt>Ages</dt><dd>6&ndash;11</dd><dt>Hours</dt><dd>9:30 a.m.&ndash;3:30 p.m.</dd><dt>Weekly fee</dt><dd>$150</dd><dt>Lunch</dt><dd>Bring your own</dd></dl><p>Extended care until 5:30 p.m.: $40 per child per week. Runs until August 15.</p></div>' +
    '<div class="pm-dc"><b>Code &amp; Create</b><dl><dt>Ages</dt><dd>8&ndash;12</dd><dt>Hours</dt><dd>9:00 a.m.&ndash;4:00 p.m.</dd><dt>Weekly fee</dt><dd>$265</dd><dt>Lunch</dt><dd>Bring your own</dd></dl><p>Laptops provided. 10% off for a second child.</p></div>' +
    '<div class="pm-dc"><b>Lake Adventures</b><dl><dt>Ages</dt><dd>10&ndash;14</dd><dt>Hours</dt><dd>8:30 a.m.&ndash;4:30 p.m.</dd><dt>Weekly fee</dt><dd>$310</dd><dt>Lunch</dt><dd>Included</dd></dl><p>Swim test on the first day. Bus leaves from the centre.</p></div>' +
    '</div><p class="pm-note" style="margin:8px 0 0">Registration opens Friday at 8:00 a.m. Spaces are limited.</p></div>',
  groups: [
  { type: 'cloze', ins: 'Read the following email about the camps. Complete the email by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Hi Lisa,</p><p>I finally looked through the camp guide from the community centre. Maya is only six, so the only camps she can join are Junior Explorers and [[12]]. Omar is nine, so he can’t do Lake Adventures for another year, which is probably a good thing, because he still hates putting his face in the water.</p><p>I think it makes the most sense to put them both in Arts in the Park. It’s the [[13]] camp on the list, and they’d be together, so we’d only have one drop-off. The only problem is the hours. Neither of us can get there by 3:30, so we would need to add [[14]], which brings the total to [[15]] a week for the two of them. That’s still less than Code &amp; Create for Omar plus Junior Explorers for Maya.</p><p>Omar keeps asking about the coding camp, though. Maybe we could send him for one week in late August, after Arts in the Park has finished? He’d have to [[16]], but at least he wouldn’t need his own laptop.</p><p>Could you ask your sister whether she could pick them up on Fridays? Then we could save a little on extended care. Please let me know what you think before Thursday, because the arts camp filled up in two days last year.</p><p>Tariq</p></div>',
    items: [
    { n: 12, o: ['Code &amp; Create', 'Arts in the Park', 'Lake Adventures', 'extended care'], a: 'B', skill: 'diagram', why: 'Only Junior Explorers (4–7) and Arts in the Park (6–11) accept a six-year-old.' },
    { n: 13, o: ['cheapest', 'shortest', 'newest', 'most popular'], a: 'A', skill: 'diagram', why: 'At $150 a week, Arts in the Park has the lowest fee in the guide.' },
    { n: 14, o: ['a second week', 'a lunch plan', 'extended care', 'a bus pass'], a: 'C', skill: 'diagram', why: 'Arts in the Park ends at 3:30, and extended care keeps children until 5:30.' },
    { n: 15, o: ['$300', '$340', '$380', '$420'], a: 'C', skill: 'diagram', why: '$150 + $40 extended care = $190 per child, and $190 × 2 children = $380.' },
    { n: 16, o: ['take a swim test', 'bring his own lunch', 'buy a laptop', 'take the bus from the centre'], a: 'B', skill: 'diagram', why: 'Code & Create says “Bring your own” lunch and provides laptops.' }
  ] },
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given.', items: [
    { n: 17, q: 'Why can’t Omar go to Lake Adventures this summer?', o: ['It is too expensive.', 'It is too far from home.', 'He is not old enough.', 'It is already full.'], a: 'C', skill: 'diagram', why: 'Lake Adventures is for ages 10–14 and Omar is nine. His dislike of water is only an extra comment.' },
    { n: 18, q: 'What does Tariq want Lisa to do?', o: ['register the children on Friday morning', 'take Fridays off work', 'call the coding camp', 'ask her sister about picking up the children'], a: 'D', skill: 'detail', why: 'He writes, “Could you ask your sister whether she could pick them up on Fridays?”' },
    { n: 19, q: 'Why does Tariq want an answer before Thursday?', o: ['The arts camp may fill up quickly.', 'Prices go up on Friday.', 'His sister is going away on Thursday.', 'Omar’s coding week starts then.'], a: 'A', skill: 'infer', why: 'Registration opens on Friday and the arts camp “filled up in two days last year,” so they must be ready to register early.' }
  ] }
  ]
},
{
  id: 'R3', title: 'Part 3: Reading for Information', mins: 10,
  heading: 'Read the following article.',
  text: '<h4>Tiny forests in Canadian cities</h4>' +
    '<p><b>A.</b> Across Canada, a growing number of cities and community groups are planting “tiny forests”: patches of woodland roughly the size of a tennis court. The idea comes from the Japanese botanist Akira Miyawaki, who developed a way of restoring native forest on damaged land. Instead of planting a few large trees far apart, as parks departments usually do, volunteers plant three or four young trees and shrubs in every square metre of soil, using only species that grow naturally in that area.</p>' +
    '<p><b>B.</b> Supporters say this crowded planting is the key to the method’s success. Because the young trees compete for light, they grow upward quickly, and because the ground is covered so densely, weeds have little chance to take hold. After two or three years of watering and weeding, a tiny forest is designed to look after itself. Planting days also tend to draw big crowds. In many projects, schoolchildren, seniors and newcomers to Canada work side by side, and organizers say the sense of shared ownership helps protect the forest from vandalism later on.</p>' +
    '<p><b>C.</b> The method has its critics. Some foresters point out that the dramatic growth rates often quoted online come from warm, wet climates, and that trees on the Prairies or in northern Quebec grow far more slowly whatever method is used. Others worry about cost. Preparing the soil properly can mean digging down a full metre and adding large amounts of compost, so a single tiny forest can cost much more than ordinary tree planting over the same area.</p>' +
    '<p><b>D.</b> For city planners, however, the attraction often has less to do with trees than with temperature. Neighbourhoods with lots of pavement and few trees can be several degrees hotter on summer afternoons than leafy areas nearby. Because tiny forests fit into spaces that are too small for a regular park, such as the corner of a school field or a strip of land beside a highway, they offer a way to bring shade to the parts of a city that need it most. Several cities now use heat maps to decide where the next forest should go.</p>',
  groups: [
  { type: 'para', ins: 'Decide which paragraph, A to D, has the information given in each statement below. Select E if the information is not given in any of the paragraphs.', items: [
    { n: 20, q: 'Tiny forests use only plants that grow naturally in the local area.', a: 'A', skill: 'locate', why: 'Paragraph A: volunteers use “only species that grow naturally in that area.”' },
    { n: 21, q: 'Planting closely together makes it hard for unwanted plants to grow.', a: 'B', skill: 'locate', why: 'Paragraph B: because the ground is covered so densely, “weeds have little chance to take hold.”' },
    { n: 22, q: 'Trees in colder parts of Canada may grow more slowly than people expect.', a: 'C', skill: 'locate', why: 'Paragraph C: trees on the Prairies or in northern Quebec “grow far more slowly whatever method is used.”' },
    { n: 23, q: 'Some cities use maps of temperature to choose where to plant.', a: 'D', skill: 'locate', why: 'Paragraph D: “Several cities now use heat maps to decide where the next forest should go.”' },
    { n: 24, q: 'Tiny forests are usually planted on old farmland.', a: 'E', skill: 'notgiven', why: 'No paragraph mentions farmland. Paragraph A mentions “damaged land” but not farms, so the answer is E.' },
    { n: 25, q: 'Involving local people may reduce damage to the forest.', a: 'B', skill: 'locate', why: 'Paragraph B: shared ownership “helps protect the forest from vandalism later on.”' },
    { n: 26, q: 'Parks departments normally leave more space between the trees they plant.', a: 'A', skill: 'locate', why: 'Paragraph A: parks departments usually plant “a few large trees far apart.”' },
    { n: 27, q: 'The work needed to prepare the ground can make tiny forests expensive.', a: 'C', skill: 'locate', why: 'Paragraph C: preparing the soil can mean digging a metre deep and adding compost, which raises the cost.' },
    { n: 28, q: 'Areas with few trees can be noticeably warmer in summer.', a: 'D', skill: 'locate', why: 'Paragraph D: neighbourhoods with lots of pavement and few trees “can be several degrees hotter on summer afternoons.”' }
  ] }
  ]
},
{
  id: 'R4', title: 'Part 4: Reading for Viewpoints', mins: 13,
  heading: 'Read the following article.',
  text: '<h4>Four-day week: a fresh start or a false promise?</h4>' +
    '<p>Last spring, the town of Elm Bay, Manitoba, became one of the first towns in the province to try a four-day work week. For six months, its 140 office staff worked 32 hours over four days, for the same pay as before. Now the town council must decide whether to make the change permanent, and the town is divided.</p>' +
    '<p>Supporters point to a staff survey carried out at the end of the trial. Sick days fell, and fewer employees said they felt exhausted at the end of the week. Mayor Linda Okafor says the trial has also helped with a problem that had worried her for years: hiring. “We were losing young engineers and planners to Winnipeg, where salaries are higher,” she says. “We can’t compete on pay, but we can compete on time. Since we started advertising the four-day week, the number of applications for each job has more than doubled.”</p>' +
    '<p>Not everyone is convinced. Gary Fehr, who owns a hardware store on Main Street, says residents have paid the price. “The town office is closed on Fridays now,” he says. “If you need a building permit, you wait an extra day. For contractors like my customers, delays cost real money.” Fehr also argues that it is unfair for town staff to work fewer hours while being paid by taxpayers who still work five days a week.</p>' +
    '<p>Researchers who study working hours say both sides have a point. Dr. Anita Shah, an economist at an Ontario university, notes that most successful four-day trials have been in offices, where the work can be reorganized: fewer meetings, shorter emails and better planning. “The question is not whether staff are happier,” she says. “They almost always are. The question is whether the public gets the same service.” She suggests that Elm Bay could keep its office open five days a week by giving staff different days off, an approach some private companies already use.</p>' +
    '<p>Council members appear to be leaning toward a compromise of this kind, and a final vote is expected in March. Whatever the result, other small towns are watching closely. At least three have already contacted Elm Bay to ask for a copy of the staff survey.</p>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the article.', items: [
    { n: 29, q: 'What happened during the trial?', o: ['Staff worked fewer hours for less pay.', 'Staff worked four days a week with no change in pay.', 'The town office closed for six months.', 'Staff could choose how many days to work.'], a: 'B', skill: 'detail', why: 'Staff worked 32 hours over four days “for the same pay as before.”' },
    { n: 30, q: 'According to the mayor, how has the four-day week helped the town?', o: ['It has saved money on salaries.', 'It has kept the town office open longer.', 'It has reduced the number of meetings.', 'It has attracted more job applicants.'], a: 'D', skill: 'attitude', why: 'The mayor says applications for each job “more than doubled” after the four-day week was advertised.' },
    { n: 31, q: 'What is Gary Fehr’s main concern?', o: ['Town staff are paid too much.', 'His own staff want a four-day week.', 'Services for residents have become slower.', 'The survey results are not accurate.'], a: 'C', skill: 'attitude', why: 'Fehr’s main point is that residents “have paid the price”: permits take an extra day because the office is closed on Fridays.' },
    { n: 32, q: 'What does Dr. Shah suggest?', o: ['giving staff different days off so the office stays open', 'paying staff for five days of work', 'ending the trial immediately', 'moving town services online'], a: 'A', skill: 'attitude', why: 'She suggests keeping the office open five days “by giving staff different days off.”' },
    { n: 33, q: 'What does the writer suggest about other small towns?', o: ['They have already started four-day weeks.', 'They are interested in what Elm Bay learns.', 'They are against the idea.', 'They have hired staff from Elm Bay.'], a: 'B', skill: 'infer', why: 'Other towns are “watching closely,” and three have asked for the staff survey.' }
  ] },
  { type: 'cloze', ins: 'The following is a comment by a visitor to the website page. Complete the comment by choosing the best option to fill in each blank.',
    html: '<div class="pm-mail"><p>I’m a building contractor in Elm Bay, and I have to say that Mr. Fehr’s comments do not match my experience. Since the trial began, my permits have actually been approved [[34]], because the planning staff seem far less rushed. Still, I understand why some residents feel the trial is [[35]], since they are paying for a service that is no longer there on Fridays. In my view, the idea from [[36]] makes the most sense: keep the four-day week, but [[37]] so that someone is always at the front desk. If the council supports this in [[38]], I think most people in town will accept it.</p><p>&mdash; Daniel P., Elm Bay</p></div>',
    items: [
    { n: 34, o: ['more slowly', 'by email', 'faster', 'less often'], a: 'C', skill: 'cloze', why: 'He disagrees with Fehr and says staff are “less rushed,” so his permits have been approved faster.' },
    { n: 35, o: ['unfair', 'too short', 'a success', 'too expensive'], a: 'A', skill: 'cloze', why: 'This repeats Fehr’s argument that the change is unfair to taxpayers who pay for the service.' },
    { n: 36, o: ['the mayor', 'Mr. Fehr', 'other small towns', 'the economist'], a: 'D', skill: 'cloze', why: 'The idea of different days off came from Dr. Shah, the economist.' },
    { n: 37, o: ['close the office on Mondays', 'give staff different days off', 'shorten staff meetings', 'reduce staff pay'], a: 'B', skill: 'cloze', why: 'Different days off for different staff is how the office can stay open every day.' },
    { n: 38, o: ['the spring', 'Friday', 'six months', 'March'], a: 'D', skill: 'cloze', why: 'The article says the final vote is expected in March.' }
  ] }
  ]
}
] },

/* ============================ WRITING ============================ */
writing: [
{ id: 'W1', title: 'Task 1: Writing an Email', mins: 27, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>You live in an apartment building. For the past two weeks, construction work on the building next door has been starting at 6:00 a.m., including on weekends. The noise wakes up you and your family, and your child has had trouble sleeping.</p><p><b>Write an email to your city’s bylaw office in about 150&ndash;200 words. Your email should do the following things:</b></p><ul><li>Describe the problem.</li><li>Explain how it is affecting you and your family.</li><li>Say what you would like the city to do about it.</li></ul>' },
{ id: 'W2', title: 'Task 2: Responding to Survey Questions', mins: 26, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>Your city has some extra money to spend on public spaces and is asking residents which project they prefer.</p><div class="pm-opts2"><div><b>Option A</b><p>Build a covered outdoor ice rink in the central park. It would be used for skating in winter and as a farmers’ market space in summer.</p></div><div><b>Option B</b><p>Expand the public library, with longer opening hours and a new quiet study area for students and newcomers.</p></div></div><p><b>Choose the option that you prefer. Explain the reasons for your choice. Write about 150&ndash;200 words.</b></p>' }
],

/* ============================ SPEAKING ============================ */
/* Real CELPIP-General Speaking has 8 tasks. This test has Tasks 1 to 4. Prep and speaking times match the real tasks. */
speaking: [
{ id: 'S1', title: 'Task 1: Giving Advice', prep: 30, speak: 90,
  q: 'A friend of yours has just moved to Canada and is looking for their first job. They have good qualifications and work experience from their home country, but after two months they have not been invited to any interviews. Advise your friend on how to find a job.' },
{ id: 'S2', title: 'Task 2: Talking about a Personal Experience', prep: 30, speak: 60,
  q: 'Talk about a time when you had to learn something new very quickly. What did you have to learn, why did you need to learn it quickly, and how did you manage?' },
{ id: 'S3', title: 'Task 3: Describing a Scene', prep: 30, speak: 60, scene: true,
  q: 'Describe some things that are happening in the picture below as well as you can. The person you are speaking to cannot see the picture.' },
{ id: 'S4', title: 'Task 4: Making Predictions', prep: 30, speak: 60, scene: true,
  q: 'In this picture, what do you think will most probably happen next?' }
]
};

/* What the picture shows, for the AI marker only. */
window.PE_TEST.sceneText = "An outdoor market in a park with three stalls: Fresh Apples, Hot Dogs and Honey. Dark clouds and rain are coming from the left while the sun is still out on the right. On the left a musician plays a guitar beside an open case with a few coins. A woman in purple takes a photo of the apple stall with her phone. An apple box is tipping over and apples are falling and rolling on the path. A man in a green cap holds the lead of a brown dog that is running away from him towards the hot dog stall, where a cook in a red cap is grilling. A person carrying three tall boxes cannot see over them and is walking near the dog and the lead. On the right a woman holding a jar of honey stands with a small child who is reaching for a red balloon tied to the honey stall.";

/* Picture for Speaking Tasks 3 and 4 (a market in a park; drawn in code so it needs no image file). */
(function () {
  function P(x, y, s, o) {
    o = o || {};
    var sk = o.skin || '#E0A97A', sh = o.shirt || '#2563EB', pa = o.pants || '#334155', ha = o.hair || '#3F2A1E';
    var sx = x - 13 * s, sy = y - 98 * s, rx = x + 13 * s, la = o.la || [-6, 46], ra = o.ra || [6, 46];
    var g = '<g stroke-linecap="round">';
    g += '<line x1="' + (x - 6 * s) + '" y1="' + (y - 50 * s) + '" x2="' + (x - 9 * s + (o.step || 0) * s) + '" y2="' + y + '" stroke="' + pa + '" stroke-width="' + 10 * s + '"/>';
    g += '<line x1="' + (x + 6 * s) + '" y1="' + (y - 50 * s) + '" x2="' + (x + 9 * s - (o.step || 0) * s) + '" y2="' + y + '" stroke="' + pa + '" stroke-width="' + 10 * s + '"/>';
    g += '<rect x="' + (x - 15 * s) + '" y="' + (y - 106 * s) + '" width="' + 30 * s + '" height="' + 60 * s + '" rx="' + 11 * s + '" fill="' + sh + '"/>';
    g += '<line x1="' + sx + '" y1="' + sy + '" x2="' + (sx + la[0] * s) + '" y2="' + (sy + la[1] * s) + '" stroke="' + sh + '" stroke-width="' + 8 * s + '"/>';
    g += '<line x1="' + rx + '" y1="' + sy + '" x2="' + (rx + ra[0] * s) + '" y2="' + (sy + ra[1] * s) + '" stroke="' + sh + '" stroke-width="' + 8 * s + '"/>';
    g += '<circle cx="' + (sx + la[0] * s) + '" cy="' + (sy + la[1] * s) + '" r="' + 4.5 * s + '" fill="' + sk + '"/><circle cx="' + (rx + ra[0] * s) + '" cy="' + (sy + ra[1] * s) + '" r="' + 4.5 * s + '" fill="' + sk + '"/>';
    g += '<circle cx="' + x + '" cy="' + (y - 122 * s) + '" r="' + 15 * s + '" fill="' + sk + '"/>';
    g += o.cap ? '<path d="M' + (x - 16 * s) + ' ' + (y - 126 * s) + ' a' + 16 * s + ' ' + 14 * s + ' 0 0 1 ' + 32 * s + ' 0 z" fill="' + o.cap + '"/><rect x="' + (x - 2 * s) + '" y="' + (y - 128 * s) + '" width="' + 24 * s + '" height="' + 4 * s + '" rx="2" fill="' + o.cap + '"/>'
      : '<path d="M' + (x - 15 * s) + ' ' + (y - 123 * s) + ' a' + 15 * s + ' ' + 15 * s + ' 0 0 1 ' + 30 * s + ' 0 q' + (-15 * s) + ' ' + (-7 * s) + ' ' + (-30 * s) + ' 0z" fill="' + ha + '"/>' + (o.long ? '<rect x="' + (x - 16 * s) + '" y="' + (y - 124 * s) + '" width="' + 7 * s + '" height="' + 26 * s + '" rx="' + 3 * s + '" fill="' + ha + '"/><rect x="' + (x + 9 * s) + '" y="' + (y - 124 * s) + '" width="' + 7 * s + '" height="' + 26 * s + '" rx="' + 3 * s + '" fill="' + ha + '"/>' : '');
    return g + (o.apron ? '<rect x="' + (x - 11 * s) + '" y="' + (y - 92 * s) + '" width="' + 22 * s + '" height="' + 44 * s + '" rx="' + 4 * s + '" fill="' + o.apron + '"/>' : '') + '</g>';
  }
  function tent(x, w, c, label) {
    var t = '<g><rect x="' + (x + 2) + '" y="200" width="6" height="178" fill="#64748B"/><rect x="' + (x + w - 8) + '" y="200" width="6" height="178" fill="#64748B"/>' +
      '<polygon points="' + (x - 12) + ',206 ' + (x + w + 12) + ',206 ' + (x + w - 18) + ',160 ' + (x + 18) + ',160" fill="' + c + '"/>';
    for (var i = 0, n = Math.round((w + 24) / 22); i < n; i++) t += '<path d="M' + (x - 12 + i * (w + 24) / n) + ' 206 a' + ((w + 24) / n / 2) + ' 11 0 0 0 ' + ((w + 24) / n) + ' 0z" fill="' + (i % 2 ? '#fff' : c) + '"/>';
    return t + '<rect x="' + (x + w / 2 - 58) + '" y="170" width="116" height="26" rx="5" fill="#fff" stroke="#0F172A" stroke-width="1.5"/><text x="' + (x + w / 2) + '" y="188" text-anchor="middle" font-size="14" font-weight="800" font-family="Arial,sans-serif" fill="#0F172A">' + label + '</text></g>';
  }
  function table(x, w, cloth) { return '<rect x="' + (x + 4) + '" y="322" width="' + (w - 8) + '" height="46" rx="3" fill="' + cloth + '"/><rect x="' + (x + 4) + '" y="318" width="' + (w - 8) + '" height="8" rx="2" fill="#92400E"/>'; }
  var s = '<svg class="pm-scene" viewBox="0 0 800 470" role="img" aria-label="A busy outdoor market in a park. Dark rain clouds are coming from the left."><defs><linearGradient id="sky" x1="0" x2="1"><stop offset="0" stop-color="#9AA9B9"/><stop offset=".45" stop-color="#CFE6F3"/><stop offset="1" stop-color="#E3F3FB"/></linearGradient></defs>' +
    '<rect width="800" height="470" fill="url(#sky)"/><circle cx="730" cy="62" r="30" fill="#FCD34D"/>' +
    '<ellipse cx="400" cy="262" rx="520" ry="46" fill="#A7D3A6"/><rect y="255" width="800" height="215" fill="#8CCB7E"/>' +
    '<polygon points="0,392 800,372 800,450 0,470" fill="#E9DCBC"/>' +
    /* rain clouds on the left */
    '<g fill="#5B6B7E"><circle cx="70" cy="72" r="34"/><circle cx="120" cy="55" r="40"/><circle cx="172" cy="74" r="32"/><rect x="60" y="72" width="128" height="34" rx="17"/></g>' +
    '<g fill="#7D8C9D"><circle cx="250" cy="58" r="24"/><circle cx="282" cy="48" r="28"/><circle cx="312" cy="62" r="22"/><rect x="240" y="58" width="80" height="26" rx="13"/></g>' +
    '<g stroke="#5B6B7E" stroke-width="3" stroke-linecap="round"><line x1="80" y1="118" x2="72" y2="138"/><line x1="110" y1="120" x2="102" y2="140"/><line x1="140" y1="118" x2="132" y2="138"/><line x1="168" y1="114" x2="160" y2="134"/><line x1="95" y1="148" x2="88" y2="166"/><line x1="152" y1="146" x2="145" y2="164"/></g>' +
    /* tree and busker */
    '<rect x="34" y="230" width="18" height="150" fill="#7C4A1E"/><circle cx="43" cy="215" r="44" fill="#3F8F47"/><circle cx="16" cy="240" r="28" fill="#3F8F47"/><circle cx="72" cy="242" r="28" fill="#4C9B53"/>' +
    tent(120, 200, '#DC2626', 'FRESH APPLES') + tent(370, 170, '#1D4ED8', 'HOT DOGS') + tent(590, 175, '#D97706', 'HONEY') +
    /* vendors behind tables */
    P(175, 372, .9, { shirt: '#15803D', apron: '#FDE68A', hair: '#1F2937', long: 1, skin: '#C68B59', ra: [22, 22] }) +
    P(404, 372, .9, { shirt: "#F8FAFC", cap: "#B91C1C", skin: "#8D5A3B", la: [-8, 44], ra: [24, 20] }) +
    P(680, 372, .9, { shirt: '#7C3AED', hair: '#6B4423', long: 1, skin: '#F1C7A5', la: [-18, 20] }) +
    table(120, 200, '#FEE2E2') + table(370, 170, '#DBEAFE') + table(590, 175, '#FEF3C7') +
    /* apple crates, one tipping over */
    '<g><rect x="138" y="296" width="44" height="24" fill="#B45309"/><rect x="190" y="296" width="44" height="24" fill="#B45309"/><g fill="#DC2626"><circle cx="148" cy="294" r="7"/><circle cx="162" cy="292" r="7"/><circle cx="175" cy="294" r="7"/><circle cx="200" cy="294" r="7"/><circle cx="214" cy="292" r="7"/><circle cx="227" cy="294" r="7"/></g>' +
    '<g transform="rotate(28 290 318)"><rect x="252" y="296" width="44" height="24" fill="#B45309"/><circle cx="262" cy="294" r="7" fill="#DC2626"/><circle cx="276" cy="292" r="7" fill="#DC2626"/></g>' +
    '<g fill="#DC2626"><circle cx="312" cy="338" r="7"/><circle cx="326" cy="372" r="7"/><circle cx="346" cy="396" r="7"/><circle cx="368" cy="410" r="7"/></g><g stroke="#94A3B8" stroke-width="2" stroke-linecap="round"><line x1="352" y1="404" x2="340" y2="404"/><line x1="376" y1="418" x2="362" y2="418"/></g></g>' +
    /* grill with smoke, honey jars */
    '<rect x="420" y="300" width="70" height="18" rx="3" fill="#334155"/><g fill="#B45309"><rect x="428" y="294" width="16" height="6" rx="3"/><rect x="450" y="294" width="16" height="6" rx="3"/><rect x="472" y="294" width="14" height="6" rx="3"/></g>' +
    '<g fill="none" stroke="#CBD5E1" stroke-width="5" stroke-linecap="round"><path d="M438 286 q-8 -14 0 -26 q8 -12 0 -24"/><path d="M466 286 q-8 -14 0 -26 q8 -12 0 -24"/></g>' +
    '<g fill="#F59E0B" stroke="#92400E" stroke-width="1.5"><rect x="612" y="296" width="18" height="22" rx="3"/><rect x="636" y="296" width="18" height="22" rx="3"/><rect x="716" y="296" width="18" height="22" rx="3"/><rect x="740" y="296" width="18" height="22" rx="3"/></g>' +
    /* customer paying at the apple stand */
    P(240, 420, 1, { shirt: '#9333EA', pants: '#1E293B', hair: '#111827', long: 1, skin: '#A86F4C', la: [-30, -12] }) +
    '<rect x="196" y="304" width="14" height="22" rx="3" fill="#0F172A"/>' +
    /* man holding the dog leash; dog pulling toward the hot dogs */
    P(300, 432, 1, { shirt: '#64748B', pants: '#1F2937', cap: '#0F766E', skin: '#E8B88F', ra: [20, 24] }) +
    '<path d="M333 350 Q390 372 430 382" fill="none" stroke="#B91C1C" stroke-width="3"/>' +
    '<g fill="#A16207"><ellipse cx="452" cy="396" rx="30" ry="15" transform="rotate(-18 452 396)"/><circle cx="430" cy="380" r="12"/><ellipse cx="424" cy="371" rx="5" ry="9" fill="#78350F"/><rect x="460" y="402" width="7" height="24" rx="3" transform="rotate(20 463 402)"/><rect x="474" y="396" width="7" height="24" rx="3" transform="rotate(30 477 396)"/><rect x="434" y="398" width="7" height="22" rx="3" transform="rotate(-30 437 398)"/><path d="M478 384 q14 -8 18 -22" stroke="#A16207" stroke-width="6" fill="none" stroke-linecap="round"/></g>' +
    /* man carrying a tall stack of boxes, walking toward the leash */
    P(560, 446, 1, { shirt: '#EA580C', pants: '#1E3A8A', skin: '#C68B59', hair: '#111827', la: [-12, -10], ra: [-12, -10], step: 6 }) +
    '<g fill="#C2915B" stroke="#7C5A2E" stroke-width="2"><rect x="528" y="326" width="58" height="36"/><rect x="532" y="290" width="54" height="36"/><rect x="526" y="254" width="58" height="36"/></g>' +
    /* parent and child; balloon floating away */
    P(668, 446, 1, { shirt: '#0EA5E9', pants: '#334155', hair: '#5B3A1E', long: 1, skin: '#F1C7A5', la: [-4, 44] }) +
    '<rect x="638" y="388" width="16" height="22" rx="3" fill="#F59E0B"/>' +
    P(724, 450, .62, { shirt: '#F43F5E', pants: '#1E3A8A', hair: '#5B3A1E', skin: '#F1C7A5', ra: [12, -34] }) +
    '<path d="M746 300 q-8 -40 4 -86" fill="none" stroke="#475569" stroke-width="1.5"/><ellipse cx="752" cy="196" rx="20" ry="24" fill="#EF4444"/><path d="M748 218 l4 7 l4 -7z" fill="#EF4444"/>' +
    /* busker under the tree */
    P(84, 420, .95, { shirt: '#16A34A', pants: '#1F2937', hair: '#111827', skin: '#8D5A3B', la: [18, 18], ra: [6, 26] }) +
    '<g><ellipse cx="96" cy="350" rx="16" ry="20" fill="#B45309"/><rect x="104" y="300" width="6" height="44" fill="#78350F" transform="rotate(30 107 322)"/></g><rect x="110" y="412" width="54" height="16" rx="4" fill="#1F2937"/><g fill="#FBBF24"><circle cx="126" cy="418" r="3"/><circle cx="140" cy="420" r="3"/><circle cx="150" cy="417" r="3"/></g>' +
    '</svg>';
  window.PE_TEST.scene = s;
})();
