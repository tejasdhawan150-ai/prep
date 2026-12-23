/* PrepEve CELPIP-General Practice Test 3.
   Original content written by PrepEve in the format of the computer-delivered CELPIP-General test.
   It is not official CELPIP material and is not connected to Paragon Testing Enterprises.
   Listening scripts are kept as data (speaker key + text) so that recorded audio can be added later:
   put files named after each section's "clip" (e.g. l1s1.mp3) in the folder set in "audio" and they play instead of browser speech. */
window.PE_TEST = {
id: 'celpip-3',
title: 'PrepEve CELPIP Practice Test 3',
audio: '',            /* e.g. '/assets/mock-celpip/audio/t3/' once recordings exist */
scene: '<img src="/assets/mock-celpip/scenes/3.webp" alt="A busy scene with many people doing different things" width="1200" height="675">',
sceneText: '',

/* ============================ LISTENING ============================ */
/* Real CELPIP-General Listening has 6 parts and 38 questions. This test has Parts 1 to 4 (24 questions). */
listening: {
narrator: { name: 'Narrator', g: 'M' },
parts: [
{
  id: 'L1', title: 'Part 1: Listening to Problem Solving',
  intro: 'Listening Part 1: Listening to Problem Solving. In this part, you will hear a conversation in three sections. You will hear each section only once. After each section, you will answer two or three questions.',
  context: 'Grace and her brother Daniel are planning a surprise party for their parents’ fortieth wedding anniversary. Grace is calling Daniel.',
  speakers: { G: { name: 'Grace', g: 'F' }, D: { name: 'Daniel', g: 'M' } },
  sections: [
  { clip: 'l1s1', script: [
    ['G', 'Daniel, do you have a minute? We have a problem with the party on Saturday.'],
    ['D', 'Oh no. Did Mom and Dad find out about it?'],
    ['G', 'No, it’s still a surprise. It’s the hall. The manager just called me. By mistake, they gave the same date to two groups. The other one is a dance school, and they booked a week before we did, so they get to keep it.'],
    ['D', 'But we paid our deposit in March! Can they do that?'],
    ['G', 'He was very sorry about it. We’ll get all our money back, and he offered us the hall on Sunday instead, for half price.'],
    ['D', 'Well, half price doesn’t sound so bad.'],
    ['G', 'Aunt Rosa and Uncle Leo fly home on Sunday morning. They’ve already changed their tickets once, just for this. I’m not doing it without them.'],
    ['D', 'No, you’re right. It has to be Saturday. How many people did we invite?'],
    ['G', 'Fifty-two, and it’s already Wednesday. I know I should be angry with the manager, but what good would that do? Let’s just find another place.']
  ], answerSecs: 90, qs: [
    { n: 1, q: 'Why can’t they use the hall on Saturday?', o: ['They forgot to pay a deposit.', 'Their party is too large.', 'The hall needs repairs.', 'Another group reserved it first.'], a: 'D', skill: 'detail', why: 'The hall gave the same date to a dance school, and the school “booked a week before we did.” Grace and Daniel paid their deposit in March.' },
    { n: 2, q: 'Why doesn’t Grace want to have the party on Sunday?', o: ['The hall costs more on Sundays.', 'Two of the guests will be leaving.', 'Her parents have other plans.', 'The dance school needs the hall.'], a: 'B', skill: 'infer', why: 'Aunt Rosa and Uncle Leo “fly home on Sunday morning,” and Grace does not want the party without them.' },
    { n: 3, q: 'What is Grace’s attitude to the problem?', o: ['She is angry with the manager.', 'She is ready to cancel the party.', 'She wants to look for a solution.', 'She wants more money back.'], a: 'C', skill: 'attitude', why: 'Grace says that being angry would not do any good. “Let’s just find another place.”' }
  ] },
  { clip: 'l1s2', script: [
    ['D', 'What about my backyard? There’s room for fifty people, and it’s free.'],
    ['G', 'I thought of that, but have you seen the forecast? It’s going to rain all weekend.'],
    ['D', 'We could rent a tent. … No, forget it. I asked about one last summer for my barbecue, and it was nine hundred dollars a day.'],
    ['G', 'That’s more than the hall! Could we use the gym at your school?'],
    ['D', 'You need a permit from the school board, and that takes at least two weeks.'],
    ['G', 'Hmm. Wait a minute. You know my friend Amira, who works at the curling club? They have a big room upstairs that’s empty all summer, because there’s no ice.'],
    ['D', 'I’ve been up there. It’s lovely. It has huge windows and even a kitchen. But what about Grandpa? With his bad knee, he can’t climb all those stairs.'],
    ['G', 'He won’t have to. They put in an elevator last year.'],
    ['D', 'Really? Then it’s perfect! Call Amira right now.'],
    ['G', 'I can’t. She’s flying home from Halifax, and she doesn’t land until three. I’ll send her a text, so it’s the first thing she sees when she turns on her phone.']
  ], answerSecs: 90, qs: [
    { n: 4, q: 'Why do they decide not to use Daniel’s backyard?', o: ['The weather will probably be bad.', 'It is too small for the guests.', 'He is having a barbecue there.', 'It is not easy for Grandpa to reach.'], a: 'A', skill: 'detail', why: 'Grace says “it’s going to rain all weekend,” and a tent costs too much. The backyard has room for fifty people.' },
    { n: 5, q: 'What can we understand about the room at the curling club?', o: ['It is used by the club all year.', 'It is too cold for a party.', 'Grandpa will be able to get to it.', 'Daniel has never been inside it.'], a: 'C', skill: 'infer', why: 'Grandpa cannot climb stairs, but the club “put in an elevator last year.” Daniel has been in the room, and it is empty in summer.' },
    { n: 6, q: 'Why can’t Grace speak to Amira now?', o: ['She is teaching at a school.', 'She is working at the club.', 'She does not have a phone.', 'She is on a plane.'], a: 'D', skill: 'detail', why: 'Amira is “flying home from Halifax” and does not land until three.' }
  ] },
  { clip: 'l1s3', script: [
    ['G', 'It’s me again. Amira called back, and the room is ours for the whole day on Saturday!'],
    ['D', 'Amazing! How much is it?'],
    ['G', 'Only two hundred dollars. But their cleaner is away, so we have to clean up ourselves before we leave.'],
    ['D', 'No problem. My kids and I will do that. What about the guests? They all have the wrong address.'],
    ['G', 'I’ll send everyone an email tonight. And I’ve already talked to the restaurant that’s bringing the food. The only one left is the bakery. They’re planning to take the cake to the old hall. They close at six, and I’m in a meeting until seven.'],
    ['D', 'I drive past the bakery on my way home. Leave it to me.'],
    ['G', 'Thanks. Mom and Dad are going to be so surprised.']
  ], answerSecs: 60, qs: [
    { n: 7, q: 'What will they have to do at the curling club?', o: ['clean the room after the party', 'pay someone to clean the room', 'leave by six o’clock', 'cook the food in the kitchen'], a: 'A', skill: 'detail', why: 'The cleaner is away, so “we have to clean up ourselves before we leave.” A restaurant is bringing the food.' },
    { n: 8, q: 'What will Daniel probably do on his way home?', o: ['pick up the cake for the party', 'tell the bakery about the new address', 'talk to the restaurant about the food', 'visit some of the guests'], a: 'B', skill: 'infer', why: 'The bakery is “planning to take the cake to the old hall.” Daniel says, “Leave it to me,” so he will give them the new address.' }
  ] }
  ]
},
{
  id: 'L2', title: 'Part 2: Listening to a Daily Life Conversation',
  intro: 'Listening Part 2: Listening to a Daily Life Conversation. You will hear a conversation. You will hear it only once. Then you will answer five questions.',
  context: 'Rohan is at the counter of a post office. He is speaking to Teresa, who works there.',
  speakers: { T: { name: 'Teresa', g: 'F' }, R: { name: 'Rohan', g: 'M' } },
  sections: [
  { clip: 'l2', script: [
    ['T', 'Next, please! Hi there, what can I do for you?'],
    ['R', 'Hi. I’d like to send this blanket to my sister in Thunder Bay. Her birthday is on Friday.'],
    ['T', 'Well, it’s Monday today. Regular mail takes about seven days. With express, it’ll be there on Wednesday.'],
    ['R', 'Then it has to be express. How much is that?'],
    ['T', 'Let me see. For this box, it’s thirty-one dollars.'],
    ['R', 'Wow. It hardly weighs anything!'],
    ['T', 'I know, but it’s not about the weight. You’re paying for the size, and most of this box is full of air. If you put the blanket in one of our big envelopes, it’ll be twenty-two.'],
    ['R', 'Let’s do that, then. Is the envelope free?'],
    ['T', 'It’s two dollars, so you still come out ahead. Now, I need her address. … This is a big apartment building, isn’t it? You’ve given me the street and the postal code, but which apartment is it?'],
    ['R', 'Oh, sorry. She just moved in. Let me look at my messages. … It’s nine-oh-four.'],
    ['T', 'Thanks. Would you like the driver to get her signature?'],
    ['R', 'Does that mean she has to be there?'],
    ['T', 'Yes. If there’s no signature, the driver can just leave it at the building’s front office.'],
    ['R', 'That’s better. She’s a nurse, so she’s out all day.'],
    ['T', 'OK. Keep your receipt, because the tracking number is on it. If the envelope doesn’t get there by Wednesday, bring us the receipt, and we’ll give you back what you paid.'],
    ['R', 'Good to know. Do you have any birthday cards?'],
    ['T', 'They’re right by the door. But hurry, we close in five minutes!']
  ], answerSecs: 150, qs: [
    { n: 9, q: 'Why does Rohan choose express mail?', o: ['His sister asked him to use it.', 'Regular mail would be too slow.', 'His package is too heavy for regular mail.', 'The price is almost the same.'], a: 'B', skill: 'detail', why: 'The birthday is on Friday and regular mail “takes about seven days,” so Rohan says it has to be express.' },
    { n: 10, q: 'Why does Rohan decide to use an envelope?', o: ['The envelope is free.', 'The box is damaged.', 'A blanket is too big for the box.', 'A smaller package costs less to send.'], a: 'D', skill: 'infer', why: 'Teresa says, “You’re paying for the size.” The envelope costs two dollars, but sending it is nine dollars cheaper.' },
    { n: 11, q: 'What did Rohan forget to put in the address?', o: ['the apartment number', 'the postal code', 'the name of the street', 'the name of the building'], a: 'A', skill: 'detail', why: 'Teresa has the street and the postal code, but she asks, “which apartment is it?”' },
    { n: 12, q: 'Why doesn’t Rohan want his sister to sign for the package?', o: ['He would have to pay more for it.', 'He wants the gift to be a surprise.', 'She will probably not be at home.', 'She is moving to a new building.'], a: 'C', skill: 'detail', why: 'With a signature, she has to be there, but Rohan says his sister is a nurse and is “out all day.”' },
    { n: 13, q: 'What can Rohan do if the package is late?', o: ['send another one for free', 'get his money back', 'call the driver', 'pick it up at the post office'], a: 'B', skill: 'detail', why: 'Teresa says that if it is late, he can bring the receipt “and we’ll give you back what you paid.”' }
  ] }
  ]
},
{
  id: 'L3', title: 'Part 3: Listening for Information',
  intro: 'Listening Part 3: Listening for Information. You will hear a conversation. You will hear it only once. Then you will answer six questions.',
  context: 'Keisha is thinking about taking a baking program. She is at a college, talking to Martin, a student adviser.',
  speakers: { K: { name: 'Keisha', g: 'F' }, M: { name: 'Martin', g: 'M' } },
  sections: [
  { clip: 'l3', script: [
    ['K', 'Hi, I’m Keisha. I emailed you about the baking certificate.'],
    ['M', 'Come in, Keisha. What would you like to know?'],
    ['K', 'Well, I work full-time in an office. I’ve been making cakes for my friends for years, and one day I’d love to do it for a living. But I can’t give up my job to study.'],
    ['M', 'You don’t have to. We have two groups, and they do exactly the same courses. The day group is finished in four months. The evening group needs ten, because it only meets on Mondays and Wednesdays, and one Saturday a month.'],
    ['K', 'Evenings would work for me. What do I need to get in?'],
    ['M', 'Just a high school diploma, from any country. You don’t need any kitchen experience. But everyone has to have a food safety certificate before the first class. You can get that online in a day.'],
    ['K', 'That’s easy enough. And what does the program cost?'],
    ['M', 'Three thousand two hundred dollars. That pays for the teaching, your uniform, and all the flour and butter you’ll ever need. You do have to buy your own knives and tools, but you can find most of them second-hand.'],
    ['K', 'Do I have to pay everything at once?'],
    ['M', 'No, you pay in four parts, starting in September. And there’s some money from the province for people who are changing careers. I’d look into that right away. Our classes don’t start until the fall, but the forms have to be in by May fifteenth.'],
    ['K', 'That’s next Friday! I’d better do that this week, then. And what happens at the end? Do you help people find work?'],
    ['M', 'Every student spends the last three weeks working in a real bakery. You don’t have to look for one, because we set that up for you. It isn’t paid, I’m afraid, but about half of our students are offered a job there afterwards.'],
    ['K', 'Three weeks. I’d have to use my vacation for that.'],
    ['M', 'Most of our evening students do.'],
    ['K', 'Could I see the kitchens before I decide?'],
    ['M', 'Of course. We have an open house at the end of the month, but it’s always very crowded. If you want to know what it’s really like, come and watch an evening class. You could even come this Wednesday.'],
    ['K', 'I’d love to. I’m free on Wednesday.'],
    ['M', 'Great. They’re making croissants, so come hungry.']
  ], answerSecs: 180, qs: [
    { n: 14, q: 'How is the evening group different from the day group?', o: ['It has fewer courses.', 'It costs less money.', 'It takes more months.', 'It meets every Saturday.'], a: 'C', skill: 'detail', why: 'The day group finishes in four months and “the evening group needs ten.” Both groups do exactly the same courses.' },
    { n: 15, q: 'What does Keisha need to have before the first class?', o: ['a food safety certificate', 'some experience in a kitchen', 'a letter from her employer', 'a diploma from a Canadian school'], a: 'A', skill: 'detail', why: 'Martin says “everyone has to have a food safety certificate before the first class.” Experience is not needed, and the diploma can be from any country.' },
    { n: 16, q: 'What is not included in the price of the program?', o: ['the uniform', 'the ingredients', 'the Saturday classes', 'the tools'], a: 'D', skill: 'detail', why: 'Martin says, “You do have to buy your own knives and tools.” The uniform, flour and butter are included.' },
    { n: 17, q: 'What will Keisha probably do this week?', o: ['pay for the first part of the program', 'ask her office for a vacation', 'apply for money from the province', 'start looking for a bakery'], a: 'C', skill: 'infer', why: 'The forms for the money from the province are due next Friday, and Keisha says, “I’d better do that this week, then.”' },
    { n: 18, q: 'What does Martin say about the three weeks in a bakery?', o: ['The college chooses the bakery.', 'The students are paid for their work.', 'The bakery always offers a job.', 'The day group does not have to do it.'], a: 'A', skill: 'detail', why: 'Martin says, “You don’t have to look for one, because we set that up for you.” It is not paid, and only about half of the students are offered a job.' },
    { n: 19, q: 'What is Keisha going to do on Wednesday?', o: ['go to an open house', 'visit a class', 'work in a bakery', 'meet Martin again'], a: 'B', skill: 'detail', why: 'Martin invites her to “come and watch an evening class” this Wednesday, and Keisha says she is free. The open house is at the end of the month.' }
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
    ['N', 'In local news, the lights are coming back on at the Starlight, the only movie theatre in Colby Falls. It closed three years ago, when the owner retired and could not find a buyer. On November fourteenth it will open again, and this time it will belong to the people who sit in the seats.'],
    ['N', 'More than four hundred residents have each paid a hundred dollars to become part owners of the theatre. Together, they will choose the films and elect seven people to run the business.'],
    ['N', 'The idea came from Imogen Dubois, a retired music teacher who was tired of driving fifty minutes to see a movie. “I put up a notice at the grocery store, and I hoped that maybe twenty people would come to the first meeting,” Dubois said. “I looked around, and there were people standing in the hallway because we had run out of chairs. That was the night I knew it would work.”'],
    ['N', 'The money from the new owners was used to buy the building. For the new roof and the heating system, the group borrowed money from a local credit union, and volunteers have spent every weekend since the spring painting the walls and fixing the old seats.'],
    ['N', 'Not everything will be the same as before. The theatre will be open only from Thursday to Sunday. And because ticket sales alone will not pay the bills, the stage will also be rented out for concerts, weddings and business meetings.'],
    ['N', 'Tickets for the opening weekend have already sold out, but the theatre still needs volunteers to sell popcorn and show people to their seats. There will be a training evening next Tuesday at seven. You don’t need to sign up. Just come to the front doors of the theatre.']
  ], answerSecs: 150, qs: [
    { n: 20, q: 'What is the news item mainly about?', o: ['a business owner who is retiring', 'a teacher who has made a film', 'a new hall for concerts and weddings', 'a town that is reopening its theatre'], a: 'D', skill: 'gist', why: 'The whole report is about residents who have bought the old movie theatre and will open it again. The concerts and weddings are only a detail.' },
    { n: 21, q: 'Why did the theatre close three years ago?', o: ['Nobody wanted to buy it.', 'Not enough people went there.', 'The roof was in bad condition.', 'The town could not pay the bills.'], a: 'A', skill: 'detail', why: 'It closed “when the owner retired and could not find a buyer.” The roof was fixed later, but it is not given as the reason.' },
    { n: 22, q: 'What surprised Imogen Dubois at the first meeting?', o: ['how long it lasted', 'how much money was raised', 'how many people came', 'how old the chairs were'], a: 'C', skill: 'detail', why: 'She hoped for twenty people, but some had to stand in the hallway because there were no more chairs.' },
    { n: 23, q: 'How did the group pay for the new roof?', o: ['by selling tickets', 'by borrowing money', 'by renting out the stage', 'by using the owners’ hundred dollars'], a: 'B', skill: 'detail', why: 'For the roof and the heating, the group “borrowed money from a local credit union.” The hundred dollars from each owner paid for the building.' },
    { n: 24, q: 'What should people do if they want to volunteer?', o: ['buy a part of the theatre', 'read the notice at the grocery store', 'send in a form', 'go to the theatre on Tuesday'], a: 'D', skill: 'detail', why: 'There is a training evening next Tuesday, and people should “just come to the front doors of the theatre.” They do not need to sign up.' }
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
  text: '<div class="pm-mail"><p class="pm-mail-h"><b>From:</b> Beatriz Moreau<br><b>To:</b> Tomasz Zielinski<br><b>Subject:</b> Six weeks in the spring?</p>' +
    '<p>Dear Tomasz,</p>' +
    '<p>It was so good to run into you at the farmers’ market last month. You looked far more relaxed than you ever did behind our front desk! Retirement clearly suits you, so I hope you’ll forgive me for interrupting it.</p>' +
    '<p>The hotel is hiring eight new people for the front desk this spring, and half of them have never worked in a hotel before. Until now, our training has always been “stand beside a colleague and watch.” This time, there won’t be enough colleagues to stand beside. That’s why I thought of you.</p>' +
    '<p>Would you come back from April 20 to the end of May, just to train the new group? It would be three mornings a week, with no evenings or weekends. You’d have your own classroom on the second floor, and you could teach the material in any order you like. We would pay you the same as when you left, and lunch in the restaurant is on us.</p>' +
    '<p>We do have a new computer system, and I’ll be honest, it took me a month to stop shouting at it. Don’t let that worry you! Yusuf, who takes care of our computers, will teach that part. What I need from you is everything that a computer can’t do: remembering a guest’s name, for example, or calming someone down after a terrible flight.</p>' +
    '<p>I still tell all our new staff about the night of the big snowstorm, when you found beds for sixty people in a hotel with eleven empty rooms. Nobody else could have done it.</p>' +
    '<p>Please give me your answer by March 27, because I have to finish the schedule that weekend. If you’d like to talk about it first, come by for coffee. I’m in my office every morning.</p>' +
    '<p>Warm regards,<br>Beatriz</p></div>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the message.', items: [
    { n: 1, q: 'Why is Beatriz writing to Tomasz?', o: ['to invite him to stay at the hotel', 'to thank him for his help in a storm', 'to ask him to manage the front desk', 'to offer him work for a short time'], a: 'D', skill: 'gist', why: 'She asks Tomasz to come back “from April 20 to the end of May, just to train the new group.” The storm is only a memory she mentions.' },
    { n: 2, q: 'What does Beatriz suggest about Tomasz’s old job?', o: ['It was easy for him.', 'It was sometimes stressful.', 'It did not pay enough.', 'It was mostly evening work.'], a: 'B', skill: 'infer', why: 'She says Tomasz now looks “far more relaxed than you ever did behind our front desk,” so the job was not relaxing.' },
    { n: 3, q: 'Why can’t the hotel train people in the usual way this time?', o: ['There are too many new people.', 'There is no free classroom.', 'The guests have complained.', 'The computer system is too old.'], a: 'A', skill: 'infer', why: 'New staff usually stand beside a colleague, but with eight new people “there won’t be enough colleagues to stand beside.”' },
    { n: 4, q: 'What does Beatriz say about the hours?', o: ['Tomasz could choose his own days.', 'Tomasz would work until the evening.', 'Tomasz would work only in the mornings.', 'Tomasz might have to work on a weekend.'], a: 'C', skill: 'detail', why: 'It would be “three mornings a week, with no evenings or weekends.” He can choose the order of the material, not the days.' },
    { n: 5, q: 'Who will teach the new staff to use the computer system?', o: ['Beatriz', 'Yusuf', 'Tomasz', 'one of the new employees'], a: 'B', skill: 'detail', why: 'Beatriz writes that Yusuf, who takes care of the computers, “will teach that part.”' },
    { n: 6, q: 'Why does Beatriz write about the snowstorm?', o: ['to explain why the hotel needs more rooms', 'to warn Tomasz about the weather', 'to show how difficult some guests are', 'to show how much she respects Tomasz'], a: 'D', skill: 'infer', why: 'She tells all the new staff about that night and says, “Nobody else could have done it.” She is praising Tomasz.' }
  ] },
  { type: 'cloze', ins: 'Here is a response to the message. Complete the response by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Dear Beatriz,</p><p>What a lovely surprise! I have to admit that my days have become [[7]], so your email came at just the right time, and I’d be happy to help. My daughter is getting married on April 18, so starting [[8]] is perfect.</p><p>I was a little nervous when I read about [[9]], but I’m glad to leave that to Yusuf. I already have some ideas for a lesson on [[10]]. We could use true stories from my years at the desk, and the new people could act them out.</p><p>Could I [[11]] next Tuesday? I’d like to see the room where I’ll be teaching. And please be careful with that snowstorm story. Eight of those sixty people slept on the floor of my office!</p><p>Tomasz</p></div>',
    items: [
    { n: 7, o: ['a little too quiet', 'busier than ever', 'much too short', 'just as I like them'], a: 'A', skill: 'cloze', why: 'The email came “at just the right time” and Tomasz is happy to work again, so his days must be too quiet.' },
    { n: 8, o: ['one week before', 'on the same day', 'later in the year', 'two days later'], a: 'D', skill: 'cloze', why: 'The wedding is on April 18 and the training starts on April 20, which is two days later.' },
    { n: 9, o: ['the free lunches', 'your classroom', 'the new computer system', 'the eight new people'], a: 'C', skill: 'cloze', why: 'Tomasz will “leave that to Yusuf,” and Yusuf is the person who will teach the computer system.' },
    { n: 10, o: ['how to deal with upset guests', 'how to repair a computer', 'how to prepare a schedule', 'how to cook for large groups'], a: 'A', skill: 'cloze', why: 'Beatriz wants Tomasz to teach things like “calming someone down after a terrible flight.”' },
    { n: 11, o: ['begin the training', 'come by for coffee', 'give you my answer', 'stay at the hotel'], a: 'B', skill: 'cloze', why: 'Beatriz invited Tomasz to “come by for coffee.” He has already given his answer, and the training starts in April.' }
  ] }
  ]
},
{
  id: 'R2', title: 'Part 2: Reading to Apply a Diagram', mins: 9,
  heading: 'Read the following price list from a ski hill.',
  text: '<div class="pm-diag"><p class="pm-diag-t">Owl Mountain Ski Hill &middot; Weekend Prices</p><div class="pm-diag-g">' +
    '<div class="pm-dc"><b>Half-Day Pass</b><dl><dt>Hours</dt><dd>12:30&ndash;4:30 p.m.</dd><dt>Adult</dt><dd>$48</dd><dt>Child 6&ndash;12</dt><dd>$30</dd><dt>Ski rental</dt><dd>$25</dd></dl><p>All hills. No lesson included.</p></div>' +
    '<div class="pm-dc"><b>Full-Day Pass</b><dl><dt>Hours</dt><dd>9:00 a.m.&ndash;4:30 p.m.</dd><dt>Adult</dt><dd>$72</dd><dt>Child 6&ndash;12</dt><dd>$45</dd><dt>Ski rental</dt><dd>$35</dd></dl><p>All hills. No lesson included.</p></div>' +
    '<div class="pm-dc"><b>Family Pass</b><dl><dt>Hours</dt><dd>9:00 a.m.&ndash;4:30 p.m.</dd><dt>2 adults + 2 children</dt><dd>$190</dd><dt>Ski rental</dt><dd>$35 each</dd></dl><p>All hills. Buy online only.</p></div>' +
    '<div class="pm-dc"><b>Beginner Package</b><dl><dt>Hours</dt><dd>10:00 a.m.&ndash;2:00 p.m.</dd><dt>Adult</dt><dd>$65</dd><dt>Child 6&ndash;12</dt><dd>$50</dd><dt>Ski rental</dt><dd>Included</dd></dl><p>90-minute lesson at 10:30. For the beginner hill only.</p></div>' +
    '</div><p class="pm-note" style="margin:8px 0 0">Children 12 and under must wear a helmet. Helmet rental: $8 per day.</p></div>',
  groups: [
  { type: 'cloze', ins: 'Read the following email about the ski hill. Complete the email by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Hi Devi,</p><p>I’m so glad that you’re coming skiing with us on Saturday! I’ve been looking at the prices. Kurt and I want to ski all day with Leo, who is twelve, and Ana, who is seven, so we’re going to get the [[12]]. If the four of us bought separate passes for the whole day, we would pay [[13]]. Everyone has their own skis and helmet except Ana, who has grown a lot since last winter. She’ll have to rent both, and that will cost another [[14]].</p><p>Now, about you! Since you’ve never skied before, I think the Beginner Package is your best choice. It’s $65, and it comes with [[15]]. A Half-Day Pass looks cheaper, but you don’t have any equipment. With the [[16]], you’d pay $73, and nobody would show you how to stop!</p><p>We’ll pick you up at 8:15 so that you’re not late for your lesson. Please bring a sandwich. The restaurant is open all day, but we once waited forty minutes there for a bowl of soup.</p><p>One more thing. I’m going to order everything online tonight. They need your height and your shoe size to get your skis ready, so could you send me those before nine?</p><p>Marisol</p></div>',
    items: [
    { n: 12, o: ['Half-Day Pass', 'Beginner Package', 'Family Pass', 'Full-Day Pass'], a: 'C', skill: 'diagram', why: 'The Family Pass is for two adults and two children and is good for the whole day. Separate passes would cost more.' },
    { n: 13, o: ['$44 more', '$44 less', '$24 more', '$34 less'], a: 'A', skill: 'diagram', why: 'Two adults at $72 and two children at $45 cost $234. The Family Pass is $190, so separate passes cost $44 more.' },
    { n: 14, o: ['$33', '$35', '$70', '$43'], a: 'D', skill: 'diagram', why: 'Ski rental with the Family Pass is $35 and a helmet is $8, so the total is $43.' },
    { n: 15, o: ['a hot lunch', 'a lesson and skis', 'a helmet and gloves', 'time on every hill'], a: 'B', skill: 'diagram', why: 'The Beginner Package has a 90-minute lesson, and ski rental is included. It is for the beginner hill only.' },
    { n: 16, o: ['ski rental', 'price of a lesson', 'helmet rental', 'cost of lunch'], a: 'A', skill: 'diagram', why: 'The Half-Day Pass is $48 for an adult and ski rental is $25, which makes $73.' }
  ] },
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given.', items: [
    { n: 17, q: 'What will Devi not be able to do on Saturday?', o: ['ski in the morning', 'ski with the family on the bigger hills', 'use skis that belong to the ski hill', 'have a lesson with a teacher'], a: 'B', skill: 'diagram', why: 'Devi will have the Beginner Package, which is for the “beginner hill only.”' },
    { n: 18, q: 'Why should Devi bring a sandwich?', o: ['The restaurant is closed in the winter.', 'The food at the restaurant is not good.', 'The drive to the ski hill is long.', 'The restaurant can be very slow.'], a: 'D', skill: 'detail', why: 'Marisol’s family “once waited forty minutes there for a bowl of soup.” The restaurant is open all day.' },
    { n: 19, q: 'Why does Marisol want an answer before nine?', o: ['The lesson starts early in the morning.', 'She needs to find some skis at home.', 'She is going to buy the passes tonight.', 'The ski hill closes at nine o’clock.'], a: 'C', skill: 'infer', why: 'She is going to “order everything online tonight,” and she needs Devi’s height and shoe size for the order.' }
  ] }
  ]
},
{
  id: 'R3', title: 'Part 3: Reading for Information', mins: 10,
  heading: 'Read the following article.',
  text: '<h4>The roads that disappear every spring</h4>' +
    '<p><b>A.</b> Every winter, in the northern parts of several provinces and territories, trucks drive across frozen lakes and rivers. Many communities in these areas have no permanent road. For most of the year, food and other goods arrive by plane or, in some places, by boat in the summer. When the water freezes, however, crews build a temporary road over the ice and the frozen ground. For a few weeks or months, people can get in their cars and drive to a larger town to shop, see a doctor or visit relatives.</p>' +
    '<p><b>B.</b> Building an ice road takes more than waiting for cold weather. Snow works like a blanket: it keeps the cold air away from the ice underneath. One of the first jobs is therefore to clear the snow, so that the ice can grow. Crews then travel slowly along the route in light vehicles and measure how thick the ice is. In weak spots, they may drill holes and pump water up onto the surface, where it freezes and adds another layer. Small cars are allowed on the road first, and heavy trucks have to wait until the ice is thicker.</p>' +
    '<p><b>C.</b> Once the road is open, everyone has to follow strict rules. The weight of a loaded truck makes the ice bend a little and pushes a wave through the water below. If the truck is moving too fast, that wave can crack the ice, especially close to the shore. For this reason, the largest trucks sometimes travel no faster than a person on a bicycle. Drivers must also leave plenty of space between their vehicles. Many of them say that the loud noises coming from the ice are frightening at first, even though ice often makes sounds when it is perfectly safe.</p>' +
    '<p><b>D.</b> For the communities at the end of the road, every week of the season counts. Fuel, building materials and heavy machines come in by truck, because sending them by air costs many times more. If the road opens late, a new school or a row of houses may have to wait for another year. As winters become warmer, the season in some areas is getting shorter and harder to plan for. Several communities would like a road that is open all year, but building one through hundreds of kilometres of rock, lakes and wet ground is slow and very expensive.</p>',
  groups: [
  { type: 'para', ins: 'Decide which paragraph, A to D, has the information given in each statement below. Select E if the information is not given in any of the paragraphs.', items: [
    { n: 20, q: 'It costs much more to bring heavy supplies in by plane.', a: 'D', skill: 'locate', why: 'Paragraph D: fuel, building materials and machines come by truck, “because sending them by air costs many times more.”' },
    { n: 21, q: 'Snow can prevent ice from getting thicker.', a: 'B', skill: 'locate', why: 'Paragraph B: snow “keeps the cold air away from the ice underneath,” so crews clear it to let the ice grow.' },
    { n: 22, q: 'Drivers need special training before they can use an ice road.', a: 'E', skill: 'notgiven', why: 'No paragraph mentions training. Paragraph C talks about rules for drivers, but not about training, so the answer is E.' },
    { n: 23, q: 'Ice roads make it possible to spend time with family in other places.', a: 'A', skill: 'locate', why: 'Paragraph A: people can “drive to a larger town to shop, see a doctor or visit relatives.”' },
    { n: 24, q: 'Driving too quickly can damage the road.', a: 'C', skill: 'locate', why: 'Paragraph C: if a truck is moving too fast, the wave under it “can crack the ice.”' },
    { n: 25, q: 'Workers sometimes add water to make the road stronger.', a: 'B', skill: 'locate', why: 'Paragraph B: in weak spots, they “pump water up onto the surface, where it freezes and adds another layer.”' },
    { n: 26, q: 'Some communities receive goods by boat for part of the year.', a: 'A', skill: 'locate', why: 'Paragraph A: goods arrive by plane or, “in some places, by boat in the summer.”' },
    { n: 27, q: 'Tourists travel north every winter to see the ice roads.', a: 'E', skill: 'notgiven', why: 'No paragraph mentions tourists. Paragraph A is about local people who drive to larger towns, so the answer is E.' },
    { n: 28, q: 'A late opening can hold up construction projects.', a: 'D', skill: 'locate', why: 'Paragraph D: if the road opens late, “a new school or a row of houses may have to wait for another year.”' }
  ] }
  ]
},
{
  id: 'R4', title: 'Part 4: Reading for Viewpoints', mins: 13,
  heading: 'Read the following article.',
  text: '<h4>No homework: a relief or a risk?</h4>' +
    '<p>Since September, students at Willow Creek Elementary School in Larkdale, Alberta, have gone home every afternoon without homework. The only thing that they are asked to do is read for twenty minutes before bed, and they can choose any book they like. In June, the school will decide whether to continue, and parents do not agree about what the answer should be.</p>' +
    '<p>Principal Naomi Castellan says that the idea came from her teachers. “They were spending an hour a day checking worksheets that had often been done by somebody’s mother,” she says. “Now they use that hour to plan better lessons.” Marks have stayed the same since September, and fewer children are tired in the morning. But that is not what pleases her most. “Our students are borrowing almost twice as many library books as they did last year,” she says. “I never expected that.”</p>' +
    '<p>Adrian Kwok, who has a daughter in grade five, is not convinced. “In two years, she’ll have homework every night,” he says. “When is she supposed to learn how to plan her time?” Kwok does not want the worksheets back. He would like the two oldest grades to have one small project a week. He also feels that he knows less about his daughter’s schoolwork than he used to. “If she was having trouble with fractions, I could see it at the kitchen table. Now I have to wait for her report card.”</p>' +
    '<p>Dr. Paul Ferreira, who trains teachers at a university in British Columbia, believes that people on both sides are asking the wrong question. “They argue about how much homework children should have,” he says. “I would ask what kind.” In his opinion, practising a new skill for ten minutes can be useful, but filling a page with things that a child can already do is a waste of time. He adds that homework is not always fair, because some children have a quiet desk and a parent who can help, while others have neither.</p>' +
    '<p>In the meantime, the school has listened to one of the complaints. Every Friday, teachers now send families a short message about the week’s lessons, along with a game that they can play together. Nobody has to play the game, but Castellan says that most families try it.</p>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the article.', items: [
    { n: 29, q: 'What do students at Willow Creek have to do at home now?', o: ['finish their worksheets', 'work on a weekly project', 'spend some time reading', 'play a game with their parents'], a: 'C', skill: 'detail', why: 'The only thing they are asked to do is “read for twenty minutes before bed.” Nobody has to play the Friday game.' },
    { n: 30, q: 'What is Naomi Castellan happiest about?', o: ['Students are choosing to read more.', 'Students are getting better marks.', 'Teachers can go home an hour earlier.', 'Parents are giving their children more help.'], a: 'A', skill: 'attitude', why: 'What pleases her most is that students are borrowing “almost twice as many library books.” Marks have stayed the same.' },
    { n: 31, q: 'What would Adrian Kwok like the school to do?', o: ['bring back the worksheets', 'give older students a little homework', 'spend more time on fractions', 'send report cards more often'], a: 'B', skill: 'attitude', why: 'Kwok does not want worksheets. He would like “the two oldest grades to have one small project a week.”' },
    { n: 32, q: 'What does Dr. Ferreira think about homework?', o: ['Children today have too much of it.', 'Parents should help with it more.', 'It is not useful for young children.', 'Its type matters more than its amount.'], a: 'D', skill: 'attitude', why: 'People argue about how much homework to give, but he “would ask what kind.” He says ten minutes of a new skill can be useful.' },
    { n: 33, q: 'Why does the school send families a message on Fridays?', o: ['Some parents felt that they were not informed.', 'Many students were asking for more games.', 'Teachers had no time to prepare report cards.', 'Families were forgetting to read together.'], a: 'A', skill: 'infer', why: 'The school “listened to one of the complaints.” Kwok complained that he knows less about his daughter’s schoolwork, and the message tells families about the lessons.' }
  ] },
  { type: 'cloze', ins: 'The following is a comment by a visitor to the website page. Complete the comment by choosing the best option to fill in each blank.',
    html: '<div class="pm-mail"><p>I teach grade seven at the school where most of these students will go next, so I understand why Mr. Kwok is [[34]]. Every September, I meet students who have never had to [[35]], and their first months with us are hard. On the other hand, I think that Dr. Ferreira has a point. When I was a young teacher, I gave my class pages of exercises that they could already do. Looking back, I can see that they were [[36]]. A small project for [[37]] sounds like a good middle way to me. It would get them ready for my class, and the teachers at Willow Creek would not have to go back to [[38]].</p><p>&mdash; Farid S., Larkdale</p></div>',
    items: [
    { n: 34, o: ['pleased with the change', 'worried about his daughter', 'angry with the teachers', 'looking for a new school'], a: 'B', skill: 'cloze', why: 'Kwok asks when his daughter will “learn how to plan her time,” and Farid has seen students who have this problem.' },
    { n: 35, o: ['read for pleasure', 'visit a library', 'organize their own time', 'write a report card'], a: 'C', skill: 'cloze', why: 'This repeats Kwok’s worry that children without homework do not learn “how to plan” their time.' },
    { n: 36, o: ['good for their marks', 'too hard for them', 'popular with parents', 'a waste of time'], a: 'D', skill: 'cloze', why: 'Dr. Ferreira says that a page of things a child “can already do is a waste of time,” and Farid agrees.' },
    { n: 37, o: ['every child in the school', 'the two oldest grades', 'students with low marks', 'the youngest children'], a: 'B', skill: 'cloze', why: 'Kwok’s idea was a project for “the two oldest grades,” who will soon move to Farid’s school.' },
    { n: 38, o: ['sending messages home', 'planning their lessons', 'checking worksheets', 'buying library books'], a: 'C', skill: 'cloze', why: 'Before the change, teachers spent “an hour a day checking worksheets.” That is what they do not want to return to.' }
  ] }
  ]
}
] },

/* ============================ WRITING ============================ */
writing: [
{ id: 'W1', title: 'Task 1: Writing an Email', mins: 27, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>Last Sunday evening, you took a long-distance bus home after visiting friends in another city. When you got home, you realized that you had left your backpack under your seat. Your laptop and some important papers are in it.</p><p><b>Write an email to the bus company in about 150&ndash;200 words. Your email should do the following things:</b></p><ul><li>Give details about your trip.</li><li>Describe the backpack and explain why you need it quickly.</li><li>Say what you would like the company to do.</li></ul>' },
{ id: 'W2', title: 'Task 2: Responding to Survey Questions', mins: 26, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>The owner of the apartment building where you live has some money to improve the building and is asking the residents which project they prefer.</p><div class="pm-opts2"><div><b>Option A</b><p>Turn the empty roof into a terrace, with tables, plants and a place to cook outdoors in the summer.</p></div><div><b>Option B</b><p>Turn the old storage room into a small fitness room, with exercise machines that residents can use all year.</p></div></div><p><b>Choose the option that you prefer. Explain the reasons for your choice. Write about 150&ndash;200 words.</b></p>' }
],

/* ============================ SPEAKING ============================ */
/* Real CELPIP-General Speaking has 8 tasks. This test has Tasks 1 to 4. Prep and speaking times match the real tasks. */
speaking: [
{ id: 'S1', title: 'Task 1: Giving Advice', prep: 30, speak: 90,
  q: 'A co-worker of yours has just rented their first apartment. It is completely empty, and they have only a small amount of money to spend on furniture and kitchen things. Advise your co-worker on how to make the apartment comfortable without spending too much.' },
{ id: 'S2', title: 'Task 2: Talking about a Personal Experience', prep: 30, speak: 60,
  q: 'Talk about a time when the weather changed your plans. What did you want to do, what happened, and what did you do instead?' },
{ id: 'S3', title: 'Task 3: Describing a Scene', prep: 30, speak: 60, scene: true,
  q: 'Describe some things that are happening in the picture below as well as you can. The person you are speaking to cannot see the picture.' },
{ id: 'S4', title: 'Task 4: Making Predictions', prep: 30, speak: 60, scene: true,
  q: 'In this picture, what do you think will most probably happen next?' }
]
};
/* scene set by install */
window.PE_TEST.scene = "<img class=\"pm-scene\" src=\"/assets/mock-celpip/scenes/3.webp\" width=\"1200\" height=\"675\" alt=\"An outdoor skating rink in a snowy city park.\" decoding=\"async\">";
/* What the picture shows, for the AI marker only. */
window.PE_TEST.sceneText = "An outdoor skating rink in a snowy city park. A boy in a blue jacket and yellow hat is skating on the left. Behind him are a snowman with a black hat and red scarf, and a man on one knee tying a little girl's skate at a bench. In the middle a girl in a red hat, skating with a tray of hot drinks, is about to bump into a boy in an orange jacket, and the drinks are spilling. On the right a dog in a red scarf is running across the ice and a man in a brown jacket and ordinary shoes is chasing it. A woman in a red coat takes a photo while the wind blows her blue hat away. A string of lights is coming loose from its pole.";
