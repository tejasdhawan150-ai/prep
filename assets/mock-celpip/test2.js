/* PrepEve CELPIP-General Practice Test 2.
   Original content written by PrepEve in the format of the computer-delivered CELPIP-General test.
   It is not official CELPIP material and is not connected to Paragon Testing Enterprises.
   Listening scripts are kept as data (speaker key + text) so that recorded audio can be added later:
   put files named after each section's "clip" (e.g. l1s1.mp3) in the folder set in "audio" and they play instead of browser speech. */
window.PE_TEST = {
id: 'celpip-2',
title: 'PrepEve CELPIP Practice Test 2',
audio: '',            /* e.g. '/assets/mock-celpip/audio/t2/' once recordings exist */
scene: '<img src="/assets/mock-celpip/scenes/2.webp" alt="A busy scene with many people doing different things" width="1200" height="675">',
sceneText: '',

/* ============================ LISTENING ============================ */
/* Real CELPIP-General Listening has 6 parts and 38 questions. This test has Parts 1 to 4 (24 questions). */
listening: {
narrator: { name: 'Narrator', g: 'M' },
parts: [
{
  id: 'L1', title: 'Part 1: Listening to Problem Solving',
  intro: 'Listening Part 1: Listening to Problem Solving. In this part, you will hear a conversation in three sections. You will hear each section only once. After each section, you will answer two or three questions.',
  context: 'Owen has just arrived at his hotel in Calgary. He is on the phone with Farah, who works at the airline’s baggage desk.',
  speakers: { O: { name: 'Owen', g: 'M' }, F: { name: 'Farah', g: 'F' } },
  sections: [
  { clip: 'l1s1', script: [
    ['O', 'Hi. I landed in Calgary about two hours ago, on the flight from Ottawa. I’m at my hotel now. I’ve just opened my suitcase, and it isn’t mine.'],
    ['F', 'Oh dear. Are you sure? Is there a name tag on it?'],
    ['O', 'No tag, but I’m sure. It’s full of children’s clothes, and there’s a teddy bear. From the outside it looks exactly like mine, grey with a black handle. There’s an airline sticker on it with a long number.'],
    ['F', 'The number helps. Could you read it to me? … Right. That bag belongs to a passenger from your flight. She told us it was missing about an hour ago.'],
    ['O', 'So she probably has mine?'],
    ['F', 'No, she left with only her handbag. She said there was one grey suitcase still going around on the belt, but it wasn’t hers. Our staff put that one in the storage room, so I’m fairly sure it’s yours.'],
    ['O', 'That’s a relief. I’m giving a talk tomorrow at nine, and my only suit is in that bag. Talking to two hundred people is no problem, I do it all the time. But I can’t do it in the shorts I’m wearing now.'],
    ['F', 'I understand. Let’s see how quickly we can fix this.']
  ], answerSecs: 90, qs: [
    { n: 1, q: 'How did Owen find out that he had the wrong suitcase?', o: ['He noticed that it was a different colour.', 'He saw another person’s things inside it.', 'He read the name on the tag.', 'He got a call from the airline.'], a: 'B', skill: 'detail', why: 'Owen opened the bag at his hotel and found that it was “full of children’s clothes.” It has no name tag, and it is the same colour as his.' },
    { n: 2, q: 'Why does Farah think that Owen’s suitcase is in the storage room?', o: ['The other passenger brought it back.', 'His name was found inside it.', 'It was sent there from Ottawa.', 'A bag like his was left on the belt.'], a: 'D', skill: 'infer', why: 'One grey suitcase was “still going around on the belt” after the flight, and staff put it in the storage room. The other passenger left with only her handbag.' },
    { n: 3, q: 'What is Owen worried about?', o: ['having nothing suitable to wear', 'speaking to a large group', 'arriving late for his talk', 'losing something expensive'], a: 'A', skill: 'attitude', why: 'Owen says that talking to two hundred people “is no problem,” but his only suit is in the bag and he cannot give his talk in shorts.' }
  ] },
  { clip: 'l1s2', script: [
    ['F', 'I’ve just talked to the storage room. They have a grey suitcase with your family name on the sticker. So we do have your bag.'],
    ['O', 'Fantastic! Can you send it to my hotel?'],
    ['F', 'We can, and it’s free. But the last van left at six this evening, and the next one goes out at ten tomorrow morning.'],
    ['O', 'I’ll be in the middle of my talk by then. I could take a taxi back to the airport, I guess, but it was sixty dollars to get here.'],
    ['F', 'You can keep the receipts and send them to us. I have to be honest, though. We pay for taxis when our staff make a mistake. When a passenger picks up the wrong bag, we usually don’t.'],
    ['O', 'Fair enough. I was on the phone, and I grabbed the first grey one I saw.'],
    ['F', 'It happens every day. There’s also the express bus from downtown. It takes longer than a taxi, but it’s only about ten dollars, and it runs every half hour until midnight.'],
    ['O', 'Ten dollars sounds a lot better. How late is your desk open?'],
    ['F', 'Until eleven. It’s only eight now, so you have plenty of time. And please bring the other suitcase with you. There’s a little boy who can’t sleep without his bear.']
  ], answerSecs: 90, qs: [
    { n: 4, q: 'Why won’t the delivery van solve Owen’s problem?', o: ['It does not go to his hotel.', 'It costs sixty dollars.', 'It will leave too late.', 'It has no space for his bag.'], a: 'C', skill: 'detail', why: 'The next van leaves at ten in the morning, and Owen’s talk starts at nine, so he will be “in the middle of” it.' },
    { n: 5, q: 'Why will the airline probably not pay for a taxi?', o: ['Owen caused the problem himself.', 'Owen has lost his receipts.', 'Owen’s hotel is too far away.', 'Owen did not call soon enough.'], a: 'A', skill: 'infer', why: 'Farah says they usually do not pay “when a passenger picks up the wrong bag,” and Owen says he grabbed the first grey one he saw.' },
    { n: 6, q: 'What does Farah say about the express bus?', o: ['It is quicker than a taxi.', 'It is cheaper than a taxi.', 'It runs all night.', 'It leaves every ten minutes.'], a: 'B', skill: 'detail', why: 'The bus is “only about ten dollars,” and a taxi is sixty. It takes longer, runs every half hour, and stops at midnight.' }
  ] },
  { clip: 'l1s3', script: [
    ['O', 'OK, I’ll take the bus. I should be there by nine-thirty. Do I just walk in through Arrivals?'],
    ['F', 'Come to Arrivals, yes, but you can’t go back into the baggage area by yourself. There’s a white phone on the wall beside door four. Pick it up, and it connects you to our desk. Someone will come out and meet you.'],
    ['O', 'White phone, door four. Should I bring my boarding pass?'],
    ['F', 'You don’t need that, just some photo ID.'],
    ['O', 'No problem. I have my driver’s licence.'],
    ['F', 'Great. And here’s a tip for the future. Tie something bright to the handle of your suitcase, so you can spot it right away.'],
    ['O', 'My daughter has a whole box of orange ribbon at home. I know exactly what I’m going to use it for.'],
    ['F', 'Perfect! I’ll tell the evening team that you’re coming.']
  ], answerSecs: 60, qs: [
    { n: 7, q: 'What should Owen do when he gets to the airport?', o: ['go straight to the baggage area', 'show his boarding pass at door four', 'wait for the delivery van', 'use the phone on the wall'], a: 'D', skill: 'detail', why: 'Farah tells him to pick up the white phone beside door four, and someone will come out. He cannot go into the baggage area by himself.' },
    { n: 8, q: 'What will Owen probably do before his next trip?', o: ['buy a brighter suitcase', 'pack his suit in a smaller bag', 'tie a ribbon on his suitcase', 'put a name tag on his suitcase'], a: 'C', skill: 'infer', why: 'Farah tells him to tie something bright to the handle, and Owen knows “exactly” what he will use the orange ribbon for.' }
  ] }
  ]
},
{
  id: 'L2', title: 'Part 2: Listening to a Daily Life Conversation',
  intro: 'Listening Part 2: Listening to a Daily Life Conversation. You will hear a conversation. You will hear it only once. Then you will answer five questions.',
  context: 'Andre is calling a dental clinic and speaking to Simone, the receptionist.',
  speakers: { S: { name: 'Simone', g: 'F' }, A: { name: 'Andre', g: 'M' } },
  sections: [
  { clip: 'l2', script: [
    ['S', 'Good morning, Lakeside Dental Clinic. This is Simone.'],
    ['A', 'Hi, it’s Andre Kowalchuk. I have a cleaning on Friday at three, but my daughter’s school has moved her concert to that afternoon. Can I change it?'],
    ['S', 'Of course. It’s only Tuesday, so there’s no late fee. Let me see. The next afternoon I have is March nineteenth, at four-fifteen.'],
    ['A', 'Hmm. I’m changing jobs, and my dental plan stops at the end of February.'],
    ['S', 'Then let’s find something sooner. Could you do a morning?'],
    ['A', 'An early one, yes. I don’t start work until ten.'],
    ['S', 'I have eight o’clock on February twenty-fourth, with Paolo.'],
    ['A', 'I always see Denise, though. Is she full?'],
    ['S', 'Denise is at home until the fall. She just had a baby boy! But Paolo has been with us for six years, and he’ll have all of Denise’s notes.'],
    ['A', 'Oh, that’s lovely news. OK, Paolo is fine.'],
    ['S', 'Great. You’re also due for X-rays. We can do them at the same visit. It only adds ten minutes.'],
    ['A', 'How much are they?'],
    ['S', 'You won’t pay anything. Your plan covers them completely, once every two years, and your last ones were three years ago.'],
    ['A', 'Then let’s do it.'],
    ['S', 'All set. Now, we have a new system. You’ll get a text two days before, and you need to answer yes. If we don’t hear from you, we’ll give your time to someone else.'],
    ['A', 'Got it. Oh, last time I came, your parking lot was closed.'],
    ['S', 'It’s open again, but the entrance has moved. You turn in from Birch Street now, not from Main.'],
    ['A', 'Good to know. Thanks, Simone.']
  ], answerSecs: 150, qs: [
    { n: 9, q: 'Why does Andre want to change his appointment?', o: ['He has to start work earlier.', 'He would have to pay a fee.', 'He has a school event to go to.', 'He wants to see a different person.'], a: 'C', skill: 'detail', why: 'Andre says his daughter’s school “has moved her concert to that afternoon.”' },
    { n: 10, q: 'Why doesn’t Andre take the appointment in March?', o: ['He is at work at that time.', 'His dental plan will be over by then.', 'His daughter has a concert that week.', 'He does not want to wait for Denise.'], a: 'B', skill: 'infer', why: 'Andre’s plan “stops at the end of February,” so a visit on March nineteenth would not be covered.' },
    { n: 11, q: 'Why can’t Denise do the cleaning?', o: ['She only works in the afternoon.', 'She has moved to another clinic.', 'She has no free appointments.', 'She is at home with a new baby.'], a: 'D', skill: 'detail', why: 'Simone says Denise “is at home until the fall” because she just had a baby boy.' },
    { n: 12, q: 'What does Simone say about the X-rays?', o: ['They will not cost Andre anything.', 'They have to be done on another day.', 'They will take about an hour.', 'They were last done two years ago.'], a: 'A', skill: 'detail', why: 'Simone says, “You won’t pay anything.” They can be done at the same visit, take ten minutes, and were last done three years ago.' },
    { n: 13, q: 'What must Andre do to keep his new appointment?', o: ['call the clinic two days before', 'pay part of the cost in advance', 'reply to a text message', 'send his notes to Paolo'], a: 'C', skill: 'detail', why: 'Andre will get a text two days before and needs “to answer yes,” or his time will be given to someone else.' }
  ] }
  ]
},
{
  id: 'L3', title: 'Part 3: Listening for Information',
  intro: 'Listening Part 3: Listening for Information. You will hear a conversation. You will hear it only once. Then you will answer six questions.',
  context: 'Lucia is visiting a community garden near her home. She is talking to Victor, who manages the garden.',
  speakers: { L: { name: 'Lucia', g: 'F' }, V: { name: 'Victor', g: 'M' } },
  sections: [
  { clip: 'l3', script: [
    ['L', 'Hello, are you Victor? I’m Lucia. I live in the apartments across the road, and I’d love to grow some vegetables here.'],
    ['V', 'Welcome, Lucia! You’ve come at a good time. We have forty-two plots, and we give them out on the second Saturday in April.'],
    ['L', 'Do I have to come early that day?'],
    ['V', 'Not any more. It used to be first come, first served, but people were lining up at five in the morning. Now we just pull names out of a hat. If you hand in a form before the end of March, you have the same chance as everyone else, even people who’ve been here for years.'],
    ['L', 'That sounds fair. And how much is a plot?'],
    ['V', 'Thirty-five dollars for the season. That pays for the water, and there’s a shed full of tools that anyone can use. We make our own compost, too, so you can help yourself to that. You just need to bring your own seeds.'],
    ['L', 'Are there any rules about what I can plant?'],
    ['V', 'A few. No trees or bushes, because their roots spread into the plot next door. And we don’t use any chemical sprays. If insects are eating your plants, come and ask me. There’s usually a natural way to deal with them.'],
    ['L', 'I grew tomatoes with my grandmother in Portugal, but I’ve never had a garden in Canada.'],
    ['V', 'Then here’s the best advice I can give you. Be patient! Every year we get a warm weekend at the beginning of May, and new people put all their plants in the ground. Then there’s one cold night, and everything dies. My tomatoes stay on my kitchen windowsill until June.'],
    ['L', 'I have a sunny kitchen, so I can do that. What if I go away in the summer? I’m visiting my family for three weeks in July.'],
    ['V', 'That’s fine, but someone has to water and weed your plot while you’re gone. We don’t have staff to do it. Most people make a deal with the gardener next to them. If a plot is left alone for more than two weeks, we give it to someone else.'],
    ['L', 'OK. Is there anything else I’d have to do?'],
    ['V', 'We have two clean-up days, one in May and one in October, and we expect everybody to be there. A lot of people also give some of their vegetables to the school kitchen across the street. That’s up to you, of course, but the kids love it.'],
    ['L', 'I’d be happy to do both. Where can I get the form?'],
    ['V', 'I have one right here.']
  ], answerSecs: 180, qs: [
    { n: 14, q: 'How does the garden decide who gets a plot?', o: ['by choosing names by chance', 'by asking who came first', 'by giving old members a place first', 'by checking who lives closest'], a: 'A', skill: 'detail', why: 'Victor says, “Now we just pull names out of a hat.” Everyone has the same chance, even people who have been there for years.' },
    { n: 15, q: 'What do gardeners have to bring themselves?', o: ['tools', 'water', 'compost', 'seeds'], a: 'D', skill: 'detail', why: 'Victor says, “You just need to bring your own seeds.” The garden provides water, tools and compost.' },
    { n: 16, q: 'What reason does Victor give for not allowing trees?', o: ['They attract insects.', 'They need chemical sprays.', 'Their roots grow into other plots.', 'They use too much water.'], a: 'C', skill: 'detail', why: 'Trees and bushes are not allowed “because their roots spread into the plot next door.”' },
    { n: 17, q: 'What should Lucia do with her tomato plants in early May?', o: ['plant them on the first warm weekend', 'keep them inside her home', 'cover them at night in the garden', 'ask Victor to look after them'], a: 'B', skill: 'infer', why: 'Victor says plants put outside in early May often die on a cold night. He keeps his tomatoes on his windowsill until June.' },
    { n: 18, q: 'What does Lucia need to do before her trip in July?', o: ['give her plot to another person', 'pay the garden staff to water it', 'ask for permission to be away', 'find someone to take care of her plot'], a: 'D', skill: 'detail', why: 'Victor says “someone has to water and weed your plot while you’re gone.” There are no staff to do it.' },
    { n: 19, q: 'What does every gardener have to do?', o: ['give vegetables to a school', 'help on two clean-up days', 'turn the compost', 'work in the school kitchen'], a: 'B', skill: 'detail', why: 'Victor says there are two clean-up days and “we expect everybody to be there.” Giving vegetables to the school is “up to you.”' }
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
    ['N', 'In local news, the town of Fernley will have some unusual workers this summer. Starting on June tenth, sixty goats will spend six weeks eating the weeds along the banks of the Fernley River.'],
    ['N', 'For years, the town has struggled to keep the riverbanks clear. Several sections are so steep that mowing machines tip over, and residents have asked the town not to spray chemicals so close to the water. Goats, on the other hand, can climb almost anywhere, and they enjoy eating the tough weeds that push out local wildflowers.'],
    ['N', 'The goats belong to Colette Marchand, a farmer from nearby Dunmore. She will move them to a new section every three days, so that they don’t eat the grass right down to the soil. “People think we just open the gate and go home,” Marchand said. “In fact, someone is with the animals day and night, and we have two dogs to keep coyotes away.”'],
    ['N', 'The town will pay twenty-eight thousand dollars for the project, about the same as it paid a crew to clear the weeds by hand last year. Parks manager Devon Hsu says the goal was never to spend less. He hopes that after three summers of goats, the weeds will be weak enough for the wildflowers to come back.'],
    ['N', 'Visitors are welcome to watch from the river path, which will stay open all summer. However, the town is asking people to keep their own dogs on a leash, and not to give the goats any food, because bread and garden plants can make them sick.'],
    ['N', 'Teachers who would like to bring a class to meet the goats can book a free visit through the town office until the end of May.']
  ], answerSecs: 150, qs: [
    { n: 20, q: 'What is the news item mainly about?', o: ['a farmer who wants to sell her goats', 'a new path beside a river', 'a natural way to control weeds', 'a rule about dogs in parks'], a: 'C', skill: 'gist', why: 'The whole report is about using goats to eat the weeds along the river. The path and the dogs are only details.' },
    { n: 21, q: 'Why can’t the town use machines in some places?', o: ['The banks are too steep.', 'The machines are too noisy.', 'The ground is too wet.', 'The machines cost too much.'], a: 'A', skill: 'detail', why: 'Several sections “are so steep that mowing machines tip over.”' },
    { n: 22, q: 'Why will the goats be moved every three days?', o: ['to keep them away from coyotes', 'to let more visitors see them', 'to stop them from getting sick', 'to protect the grass'], a: 'D', skill: 'detail', why: 'They are moved “so that they don’t eat the grass right down to the soil.” Dogs keep the coyotes away.' },
    { n: 23, q: 'What does Devon Hsu say about the project?', o: ['It will be finished in one summer.', 'It was not planned to save money.', 'It needs more workers.', 'It was suggested by a farmer.'], a: 'B', skill: 'detail', why: 'Hsu says “the goal was never to spend less.” The cost is about the same as last year, and he expects the work to take three summers.' },
    { n: 24, q: 'What does the town ask visitors to do?', o: ['keep their dogs on a leash', 'bring bread for the goats', 'stay off the river path', 'book their visit in May'], a: 'A', skill: 'detail', why: 'People must keep “their own dogs on a leash.” The path stays open, feeding is not allowed, and only teachers need to book.' }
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
  text: '<div class="pm-mail"><p class="pm-mail-h"><b>From:</b> Walter Lindqvist<br><b>To:</b> Priya Nair<br><b>Subject:</b> The cottage in August</p>' +
    '<p>Hi Priya,</p>' +
    '<p>Of course you can use the cottage! Ingrid and I will be at our son’s place in Kelowna for most of August, so it would only sit empty. The week of August 9 to 16 is best for us, because my brother’s family has already asked for the week after that.</p>' +
    '<p>Here are a few things you should know. The last four kilometres of the road are gravel, and there are no street lights and no sign at the turn, just a blue mailbox with our name on it. Most guests who arrive at night end up at the wrong house, so try to get there before sunset.</p>' +
    '<p>The water in the taps comes straight from the lake. It’s fine for dishes and showers, but please don’t drink it. The village store sells big bottles of water, but it closes at five and doesn’t open at all on Sundays, so I would buy some in the city before you leave.</p>' +
    '<p>The canoe is under the deck, and you’re welcome to take it out any time. The life jackets are in the shed, including two small ones that should fit your girls. The motorboat is another story. The engine keeps stopping, and I haven’t had time to get it looked at, so please leave it where it is.</p>' +
    '<p>I won’t take any money from you, so don’t even ask! If you really want to do something for us, the front steps need painting. The paint and brushes are in the shed, and it shouldn’t take more than an hour or two.</p>' +
    '<p>I’ll leave the key with Marg, in the green house next door. Her children live far away and she gets very few visitors, so please say yes if she offers you tea. It would make her week.</p>' +
    '<p>Enjoy the lake,<br>Walter</p></div>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the message.', items: [
    { n: 1, q: 'Why is Walter writing to Priya?', o: ['to invite her to stay with him in Kelowna', 'to say she can use his cottage and give advice', 'to ask her to repair his boat before the summer', 'to complain about guests who arrive at night'], a: 'B', skill: 'gist', why: 'Walter begins, “Of course you can use the cottage!” and then explains what she should know. That is the purpose of the whole message.' },
    { n: 2, q: 'Why does Walter want Priya to arrive before sunset?', o: ['The village store closes early.', 'Marg goes to bed early.', 'The road is closed at night.', 'The cottage is hard to find in the dark.'], a: 'D', skill: 'infer', why: 'There are “no street lights and no sign at the turn,” and most guests who arrive at night “end up at the wrong house.”' },
    { n: 3, q: 'Why should Priya buy water in the city?', o: ['The village store may be closed.', 'The village store does not sell water.', 'Water is cheaper in the city.', 'The taps do not always work.'], a: 'A', skill: 'infer', why: 'The village store sells water, but it “closes at five and doesn’t open at all on Sundays,” so she may not be able to buy any there.' },
    { n: 4, q: 'What does Walter say about the motorboat?', o: ['It is kept under the deck.', 'His brother is going to use it.', 'It is not working properly.', 'It has no life jackets.'], a: 'C', skill: 'detail', why: 'Walter writes that “the engine keeps stopping.” It is the canoe that is under the deck.' },
    { n: 5, q: 'What could Priya do to thank Walter?', o: ['paint part of the cottage', 'pay for the week', 'clean out the shed', 'buy a new engine'], a: 'A', skill: 'detail', why: 'Walter says the front steps need painting. He will not take any money.' },
    { n: 6, q: 'What does Walter suggest about Marg?', o: ['She is often away in August.', 'She does not like noisy guests.', 'She takes care of the cottage.', 'She would enjoy some company.'], a: 'D', skill: 'infer', why: 'Marg “gets very few visitors,” and having tea with Priya “would make her week.”' }
  ] },
  { type: 'cloze', ins: 'Here is a response to the message. Complete the response by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Dear Walter,</p><p>You and Ingrid are so generous! The week you suggested is perfect for us, because I [[7]]. We’ll leave home early in the morning so that we can [[8]]. I’ll also make sure that we have enough [[9]] in the car, as you suggested.</p><p>You’ll be happy to hear that my husband painted houses for a living when he was a student, so your [[10]] will look like new when you come back. The girls can’t wait to try [[11]], and I promise that nobody will touch the other one.</p><p>Please tell your neighbour that we would love to have tea with her. I’ll bring one of my lemon cakes! Have a wonderful time with your son.</p><p>Priya</p></div>',
    items: [
    { n: 7, o: ['will be in Kelowna that week', 'have to be back at work on August 17', 'want to be there with your brother', 'cannot take a vacation until September'], a: 'B', skill: 'cloze', why: 'Walter offered August 9 to 16. Being back at work on August 17 is the only reason that makes this week “perfect.”' },
    { n: 8, o: ['look for the blue mailbox in daylight', 'have dinner with you and Ingrid', 'miss the bad weather on the lake', 'meet your brother at the cottage'], a: 'A', skill: 'cloze', why: 'Walter advised her to arrive before sunset, because the turn is marked only by “a blue mailbox.” His brother comes a week later.' },
    { n: 9, o: ['paint', 'warm clothing', 'drinking water', 'life jackets'], a: 'C', skill: 'cloze', why: 'Walter suggested buying water in the city. The paint and the life jackets are already in the shed.' },
    { n: 10, o: ['motorboat', 'front steps', 'green house', 'mailbox'], a: 'B', skill: 'cloze', why: 'Walter wrote that “the front steps need painting.” The green house is Marg’s.' },
    { n: 11, o: ['the motorboat', 'the tea', 'the gravel road', 'the canoe'], a: 'D', skill: 'cloze', why: 'There are two boats. Guests may use the canoe, but “the other one,” the motorboat, must stay where it is.' }
  ] }
  ]
},
{
  id: 'R2', title: 'Part 2: Reading to Apply a Diagram', mins: 9,
  heading: 'Read the following price list from a truck rental company.',
  text: '<div class="pm-diag"><p class="pm-diag-t">Harbour Street Truck Rentals &middot; Price List</p><div class="pm-diag-g">' +
    '<div class="pm-dc"><b>Cargo Van</b><dl><dt>Holds</dt><dd>1 room</dd><dt>Price per day</dt><dd>$45</dd><dt>Price per km</dt><dd>$0.30</dd><dt>Seats</dt><dd>2</dd></dl><p>Fits in most parking garages.</p></div>' +
    '<div class="pm-dc"><b>Small Truck</b><dl><dt>Holds</dt><dd>2 rooms</dd><dt>Price per day</dt><dd>$60</dd><dt>Price per km</dt><dd>$0.35</dd><dt>Seats</dt><dd>2</dd></dl><p>Easy to drive in the city.</p></div>' +
    '<div class="pm-dc"><b>Medium Truck</b><dl><dt>Holds</dt><dd>4 rooms</dd><dt>Price per day</dt><dd>$85</dd><dt>Price per km</dt><dd>$0.40</dd><dt>Seats</dt><dd>3</dd></dl><p>Loading ramp included.</p></div>' +
    '<div class="pm-dc"><b>Large Truck</b><dl><dt>Holds</dt><dd>6 rooms</dd><dt>Price per day</dt><dd>$120</dd><dt>Price per km</dt><dd>$0.50</dd><dt>Seats</dt><dd>3</dd></dl><p>Loading ramp included. Drivers must be 25 or older.</p></div>' +
    '</div><p class="pm-note" style="margin:8px 0 0">Saturdays and Sundays: add $15 per day. Cart for heavy items: $10 per day. All prices include gas and insurance.</p></div>',
  groups: [
  { type: 'cloze', ins: 'Read the following email about the trucks. Complete the email by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Hi Luke,</p><p>I’ve been looking at the price list from the truck rental place on Harbour Street. We have three rooms of furniture, so the two smallest ones won’t work. The Large Truck has more than enough space, but at 23 and 22, we’re [[12]]. That leaves only the [[13]]. I think it’s a good choice anyway, because it comes with a [[14]], and we’ll be very glad to have one when we move Grandma’s piano.</p><p>I’ve also worked out the cost. The new apartment is 20 kilometres from here, so we would drive 40 kilometres there and back. If we move on Saturday, as we planned, the truck will cost us [[15]]. A cart would be extra, but Ade has one that we can borrow for free. I know that we would [[16]] if we moved on a weekday, but I don’t want either of us to lose a day’s pay.</p><p>Ade has also offered to spend the whole day helping us, and would like to ride with us in the truck. Isn’t that kind?</p><p>Could you measure the piano tonight? I want to be sure that it will go through the new front door. I’m going to reserve the truck tomorrow. It’s the last weekend of the month, and that’s when everybody moves, so I don’t want to leave it too late.</p><p>Hannah</p></div>',
    items: [
    { n: 12, o: ['not going to need a ramp', 'not able to pay for the gas', 'too many people for the seats', 'too young to drive it'], a: 'D', skill: 'diagram', why: 'For the Large Truck, “drivers must be 25 or older,” and Hannah and Luke are 23 and 22.' },
    { n: 13, o: ['Cargo Van', 'Small Truck', 'Medium Truck', 'Large Truck'], a: 'C', skill: 'diagram', why: 'They have three rooms of furniture. The Medium Truck holds four rooms and has no age rule.' },
    { n: 14, o: ['cart', 'loading ramp', 'free driver', 'parking space'], a: 'B', skill: 'diagram', why: 'The price list says “Loading ramp included” for the Medium Truck. A cart costs extra.' },
    { n: 15, o: ['$116', '$101', '$126', '$108'], a: 'A', skill: 'diagram', why: '$85 for the day + $15 for Saturday + $16 for the distance (40 km × $0.40) = $116.' },
    { n: 16, o: ['get a bigger truck', 'drive a shorter distance', 'not pay for insurance', 'save $15'], a: 'D', skill: 'diagram', why: 'The company adds $15 a day on Saturdays and Sundays, so a weekday is $15 cheaper.' }
  ] },
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given.', items: [
    { n: 17, q: 'Can Ade ride in the truck with Hannah and Luke?', o: ['Yes, there is a seat for Ade.', 'Yes, but it costs $10 more.', 'No, there are only two seats.', 'No, Ade is not old enough.'], a: 'A', skill: 'diagram', why: 'The Medium Truck has three seats, so there is room for Hannah, Luke and Ade.' },
    { n: 18, q: 'What does Hannah ask Luke to do?', o: ['reserve the truck', 'measure the piano', 'borrow a cart', 'take a day off work'], a: 'B', skill: 'detail', why: 'She writes, “Could you measure the piano tonight?” Hannah will reserve the truck herself.' },
    { n: 19, q: 'Why does Hannah want to reserve the truck tomorrow?', o: ['Prices go up at the end of the month.', 'She has to leave her apartment then.', 'Other people will want trucks that weekend.', 'The company is closed on Saturdays.'], a: 'C', skill: 'infer', why: 'The move is on the last weekend of the month, “that’s when everybody moves,” so the trucks may all be taken.' }
  ] }
  ]
},
{
  id: 'R3', title: 'Part 3: Reading for Information', mins: 10,
  heading: 'Read the following article.',
  text: '<h4>From tree to table: the story of maple syrup</h4>' +
    '<p><b>A.</b> Long before settlers arrived from Europe, Indigenous peoples in eastern North America were collecting the sap of maple trees and turning it into sugar. Today, most of the world’s maple syrup comes from Canada, and most of Canada’s comes from Quebec. Farmers prefer sugar maples, because their sap is sweeter than that of other kinds of maple. A tree usually has to be about forty years old before it is large enough to be used, but if farmers are careful, it can then give sap every spring for generations.</p>' +
    '<p><b>B.</b> The season depends completely on the weather. Sap flows best when it is below zero at night and above zero during the day. This movement between cold and warm creates pressure inside the tree, which pushes the sap out through a small hole in the trunk. In most areas, the right conditions last for only a few weeks in early spring. A long cold spell stops the flow, while a week of hot weather can end the season altogether. Once the buds on the branches begin to open, farmers stop collecting, because syrup made after that point has an unpleasant taste.</p>' +
    '<p><b>C.</b> Fresh sap looks like water and is only slightly sweet. It takes about forty litres of it to make a single litre of syrup, and for centuries this meant boiling the sap for hours over a wood fire. Many farms still hang metal buckets on a few of their trees, because visitors enjoy seeing them. In fact, most of the sap now travels through plastic tubes that run from tree to tree and down to the sugar house. Larger farms also use special filters that take out much of the water before the boiling begins, which saves a great deal of fuel.</p>' +
    '<p><b>D.</b> In stores, maple syrup is sorted by colour. Syrup from the beginning of the season is usually light and has a delicate flavour, while syrup from the last weeks is darker and tastes stronger. Dark syrup is not lower in quality, and many cooks prefer it for baking, because its flavour does not disappear in the oven. Shoppers should read the label carefully, however. Some bottles that look like maple syrup contain mostly corn syrup, with colour and flavour added. The real product contains nothing except sap.</p>',
  groups: [
  { type: 'para', ins: 'Decide which paragraph, A to D, has the information given in each statement below. Select E if the information is not given in any of the paragraphs.', items: [
    { n: 20, q: 'A large amount of sap is needed to make a small amount of syrup.', a: 'C', skill: 'locate', why: 'Paragraph C: “It takes about forty litres of it to make a single litre of syrup.”' },
    { n: 21, q: 'Farmers have to wait many years before they can use a new tree.', a: 'A', skill: 'locate', why: 'Paragraph A: a tree usually has to be “about forty years old before it is large enough to be used.”' },
    { n: 22, q: 'Syrup made too late in the spring does not taste good.', a: 'B', skill: 'locate', why: 'Paragraph B: after the buds begin to open, the syrup “has an unpleasant taste.”' },
    { n: 23, q: 'Maple syrup is healthier than ordinary sugar.', a: 'E', skill: 'notgiven', why: 'No paragraph says anything about health. Paragraph A mentions sugar, but only as something made from sap, so the answer is E.' },
    { n: 24, q: 'Some people choose a stronger syrup when they are baking.', a: 'D', skill: 'locate', why: 'Paragraph D: dark syrup tastes stronger, and “many cooks prefer it for baking.”' },
    { n: 25, q: 'Some old equipment is kept mainly for tourists to look at.', a: 'C', skill: 'locate', why: 'Paragraph C: farms still hang metal buckets “because visitors enjoy seeing them.”' },
    { n: 26, q: 'One type of maple has more sugar in its sap than the others.', a: 'A', skill: 'locate', why: 'Paragraph A: farmers prefer sugar maples, “because their sap is sweeter than that of other kinds of maple.”' },
    { n: 27, q: 'Some products look like maple syrup but are made from something else.', a: 'D', skill: 'locate', why: 'Paragraph D: some bottles that look like maple syrup “contain mostly corn syrup.”' },
    { n: 28, q: 'Changes in temperature make the sap move out of the tree.', a: 'B', skill: 'locate', why: 'Paragraph B: the movement between cold and warm “creates pressure inside the tree, which pushes the sap out.”' }
  ] }
  ]
},
{
  id: 'R4', title: 'Part 4: Reading for Viewpoints', mins: 13,
  heading: 'Read the following article.',
  text: '<h4>Main Street without cars: a gift or a mistake?</h4>' +
    '<p>Last summer, the town of Port Ansel, Ontario, closed four blocks of its Main Street to cars from the beginning of July to the end of August. In place of traffic and parking spots, there were restaurant tables, flower boxes and a small stage for musicians. Now the town council has to decide whether to do it again, and opinions are divided.</p>' +
    '<p>Rosalind Achebe, who owns a café in the middle of the closed section, had expected a quiet summer. “I spoke against the idea at the council meeting,” she admits. “I thought nobody would walk five minutes from a parking lot just for a coffee. I was completely wrong. We put eight tables outside, and I had to hire two more students to keep up with the orders.”</p>' +
    '<p>A few doors away, the picture looks very different. Bernard Tull sells and repairs sewing machines, and his sales fell by a third during those two months. “Nobody is going to carry a sewing machine for four blocks,” he says. “My customers need to stop at the door.” Tull is not asking the council to give up the plan. He would simply like cars to be allowed in until eleven every morning, so that people can pick up and drop off heavy things.</p>' +
    '<p>Dr. Miriam Kovacs, who has studied street closings in several countries, says that both stories are typical. Restaurants and gift shops usually gain, while stores that sell large or heavy goods often lose. “A town can be doing better as a whole while some owners are in real trouble,” she says. In her experience, the towns that do best announce their plans a full year ahead. That gives every business time to change its hours, its deliveries and its staff.</p>' +
    '<p>People who live nearby had a complaint of their own: drivers were parking in front of their homes. In fact, the large lot behind the arena was half empty all summer, and the town has already ordered new signs to point drivers toward it. The council will vote in November. Tull has been invited to speak at the meeting, and the mayor says that any new plan “will have some of Bernard’s thinking in it.”</p>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the article.', items: [
    { n: 29, q: 'What happened in Port Ansel last summer?', o: ['Part of Main Street was closed to cars.', 'New parking spots were added on Main Street.', 'All the restaurants on Main Street moved outside.', 'Four stores on Main Street had to close.'], a: 'A', skill: 'detail', why: 'The town “closed four blocks of its Main Street to cars” in July and August. Parking spots were removed, not added.' },
    { n: 30, q: 'What does Rosalind Achebe think about the plan now?', o: ['She still believes it was a mistake.', 'She thinks the parking lot is too far away.', 'She worries that it creates too much work.', 'She admits that it was good for her café.'], a: 'D', skill: 'attitude', why: 'She spoke against the idea at first, but now says, “I was completely wrong,” because she had to hire more staff.' },
    { n: 31, q: 'What does Bernard Tull want the council to do?', o: ['cancel the plan for next summer', 'let cars in for part of the day', 'pay him for the sales that he lost', 'move the parking lot closer'], a: 'B', skill: 'attitude', why: 'He is “not asking the council to give up the plan.” He wants cars to be allowed in “until eleven every morning.”' },
    { n: 32, q: 'According to Dr. Kovacs, what do the most successful towns do?', o: ['They help stores that lose money.', 'They close streets only in the evening.', 'They tell businesses about their plans early.', 'They keep heavy goods off the main street.'], a: 'C', skill: 'attitude', why: 'She says the towns that do best “announce their plans a full year ahead,” so businesses have time to prepare.' },
    { n: 33, q: 'What does the last paragraph suggest about the council?', o: ['It has decided to keep the street open.', 'It may change the plan to help some stores.', 'It does not care about the complaints.', 'It is planning to build a new parking lot.'], a: 'B', skill: 'infer', why: 'Tull will speak at the meeting, and the mayor says a new plan “will have some of Bernard’s thinking in it.” The vote has not happened yet.' }
  ] },
  { type: 'cloze', ins: 'The following is a comment by a visitor to the website page. Complete the comment by choosing the best option to fill in each blank.',
    html: '<div class="pm-mail"><p>I own a small bookstore on Main Street, and my experience last summer was a lot like [[34]]. I was nervous when the cars disappeared, but by the end of August my sales were [[35]]. Still, I feel sorry for Mr. Tull. A customer can put a novel in a bag, but a sewing machine is [[36]]. His idea of [[37]] sounds fair to me, as long as the street belongs to people on foot by lunchtime. As for parking, most visitors simply don’t know about the lot [[38]], so I’m happy that the town is doing something about that.</p><p>&mdash; Nadine C., Port Ansel</p></div>',
    items: [
    { n: 34, o: ['Mr. Tull’s', 'Dr. Kovacs’s', 'the mayor’s', 'Ms. Achebe’s'], a: 'D', skill: 'cloze', why: 'Nadine was nervous at first and then changed her mind, just like Rosalind Achebe, the café owner.' },
    { n: 35, o: ['better than ever', 'down by a third', 'slower than usual', 'close to zero'], a: 'A', skill: 'cloze', why: 'The word “but” shows a good surprise after her worry, and Ms. Achebe’s business did very well. Sales “down by a third” is Mr. Tull’s story.' },
    { n: 36, o: ['easy to repair', 'cheaper to buy online', 'too heavy to carry far', 'not used very often'], a: 'C', skill: 'cloze', why: 'She compares it with a novel in a bag. Tull said nobody “is going to carry a sewing machine for four blocks.”' },
    { n: 37, o: ['closing the cafés earlier', 'letting cars in every morning', 'moving the stores to the arena', 'putting tables on the street'], a: 'B', skill: 'cloze', why: 'Tull wants cars to be allowed in “until eleven every morning,” which fits with a street free of cars by lunchtime.' },
    { n: 38, o: ['behind the arena', 'on Main Street', 'beside the café', 'in front of their homes'], a: 'A', skill: 'cloze', why: 'The article says that the large lot “behind the arena” was half empty and that new signs have been ordered.' }
  ] }
  ]
}
] },

/* ============================ WRITING ============================ */
writing: [
{ id: 'W1', title: 'Task 1: Writing an Email', mins: 27, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>Two months ago, you cancelled your membership at a gym in your neighbourhood. However, the gym is still taking the monthly fee from your bank account. You have called the front desk twice, but nobody has called you back.</p><p><b>Write an email to the manager of the gym in about 150&ndash;200 words. Your email should do the following things:</b></p><ul><li>Explain the problem.</li><li>Describe what you have already done about it.</li><li>Say what you would like the manager to do.</li></ul>' },
{ id: 'W2', title: 'Task 2: Responding to Survey Questions', mins: 26, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>The company that you work for wants to improve its employees’ working day. It can make one change this year and is asking employees which one they prefer.</p><div class="pm-opts2"><div><b>Option A</b><p>Renovate the lunch room, with a full kitchen, comfortable chairs and an outdoor eating area.</p></div><div><b>Option B</b><p>Let employees choose their own starting time, at any time between 7:00 and 10:00 in the morning.</p></div></div><p><b>Choose the option that you prefer. Explain the reasons for your choice. Write about 150&ndash;200 words.</b></p>' }
],

/* ============================ SPEAKING ============================ */
/* Real CELPIP-General Speaking has 8 tasks. This test has Tasks 1 to 4. Prep and speaking times match the real tasks. */
speaking: [
{ id: 'S1', title: 'Task 1: Giving Advice', prep: 30, speak: 90,
  q: 'Your cousin is planning to go camping for the first time this summer, with two young children. They have never slept in a tent before, and they do not own any camping equipment. Advise your cousin on how to prepare for the trip.' },
{ id: 'S2', title: 'Task 2: Talking about a Personal Experience', prep: 30, speak: 60,
  q: 'Talk about a time when you helped someone you did not know. Who was the person, what help did they need, and how did you feel afterwards?' },
{ id: 'S3', title: 'Task 3: Describing a Scene', prep: 30, speak: 60, scene: true,
  q: 'Describe some things that are happening in the picture below as well as you can. The person you are speaking to cannot see the picture.' },
{ id: 'S4', title: 'Task 4: Making Predictions', prep: 30, speak: 60, scene: true,
  q: 'In this picture, what do you think will most probably happen next?' }
]
};
/* scene set by install */
window.PE_TEST.scene = "<img class=\"pm-scene\" src=\"/assets/mock-celpip/scenes/2.webp\" width=\"1200\" height=\"675\" alt=\"A busy caf\u00e9. A waiter with a full tray is about to step on a toy car.\" decoding=\"async\">";
/* What the picture shows, for the AI marker only. */
window.PE_TEST.sceneText = "A busy cafe. On the left a smiling waiter in a black waistcoat balances a tall two-level tray of colourful drinks and is about to step on a red toy car on the floor. Behind him a little girl in a pink dress stands on tiptoe on a chair, one leg in the air, reaching for a chocolate cake on the counter. In the middle a bearded man in a green jumper and a woman in a yellow top take a selfie. A chef in a white hat waves through the kitchen window while his pan smokes behind him. An older man has fallen asleep on a laptop at a small table, and his coffee cup is tipping at the edge of the table. On the right a brown and white dog is looking in through the open glass door.";
