/* PrepEve IELTS Mock Test 2 - original content written by PrepEve in the format of the real IELTS test. */
window.PE_TEST = {
id: 2,
title: 'PrepEve IELTS Mock Test 2',
full: true,
audio: '/assets/mock/audio/t2/',

/* ============================ LISTENING ============================ */
listening: { parts: [
{
  title: 'Part 1',
  intro: 'You will hear a woman phoning a holiday cottage company to ask about a booking. First, you have some time to look at questions 1 to 5.',
  intro2: 'Before you hear the rest of the conversation, you have some time to look at questions 6 to 10.',
  split: 20,
  groups: [
    { type: 'gap', from: 1, to: 5,
      instructions: 'Complete the form below. Write ONE WORD AND/OR A NUMBER for each answer.',
      html: '<h4>Seaview Holiday Cottages: enquiry form</h4><table class="pe-form"><tr><td>Name:</td><td>Emma [[1]]</td></tr><tr><td>Guests:</td><td>[[2]] adults and two children</td></tr><tr><td>Arrival date:</td><td>Saturday [[3]] July</td></tr><tr><td>Length of stay:</td><td>[[4]] nights</td></tr><tr><td>Property chosen:</td><td>[[5]] Cottage</td></tr></table>' },
    { type: 'gap', from: 6, to: 10,
      instructions: 'Complete the notes below. Write ONE WORD AND/OR A NUMBER for each answer.',
      html: '<h4>Booking details</h4><ul><li>Price per night: £[[6]]</li><li>Deposit to pay today: [[7]] per cent</li><li>Extra item to be put in the cottage: a [[8]]</li><li>Guests must bring their own [[9]]</li><li>Keys are kept at the [[10]]</li></ul>' }
  ],
  answers: {1:['Whitcombe'],2:['3','three'],3:['22','22nd','twenty-second','twenty second'],4:['5','five'],5:['Harbour','Harbor'],6:['125','125.00'],7:['30','thirty'],8:['cot'],9:['towels'],10:['bakery']},
  explain: {
    1: 'The man starts to spell it without an H, and she corrects him: W, H, I, T, C, O, M, B, E.',
    2: 'She first says four adults, but her brother cannot come, so it is now three.',
    3: 'She asks for the fifteenth, but that weekend is full. She accepts the twenty-second.',
    4: 'She would like four nights, but the minimum stay in July is five, so she agrees to five.',
    5: 'Rose Cottage has a small bedroom and Orchard Cottage is closed. She chooses the one on the seafront, Harbour Cottage.',
    6: 'The normal price is 145 pounds and the spring price is 110. With the offer she pays 125.',
    7: 'The deposit used to be twenty per cent, but it is thirty per cent now.',
    8: 'A high chair is already there and she does not want a stair gate. She asks for a cot.',
    9: 'Sheets and kitchen things are provided. The one thing they do not provide is towels.',
    10: 'The keys used to be at the post office, but it has closed. Now they are at the bakery.'
  },
  script: [
    ['M','Good afternoon, Seaview Holiday Cottages, Tom speaking. How can I help?'],
    ['F','Oh, hello. I’ve been looking at your website, and I’m hoping to rent a cottage for a few days this summer, if you’ve got anything left.'],
    ['M','We’ve still got one or two, yes. Let me just open an enquiry form. Could I take your name, please?'],
    ['F','Yes, it’s Emma Whitcombe.'],
    ['M','Is that W, I, T?'],
    ['F','No, there’s an H in it. It’s W, H, I, T, C, O, M, B, E.'],
    ['M','Lovely, thank you. And how many of you will there be?'],
    ['F','There’ll be four adults and two, oh, no, hang on. My brother’s just told me he can’t get away from work. So that’s three adults now, and two children.'],
    ['M','That’s fine. And when were you hoping to come?'],
    ['F','We were thinking of the fifteenth of July, because that’s when the schools finish here.'],
    ['M','Ah. The fifteenth’s a problem, I’m afraid. We’re completely full that weekend. The first Saturday I can offer you is the twenty-second.'],
    ['F','Let me just look at the calendar. The twenty-second. Yes, that would work. It’s actually better for my husband.'],
    ['M','Great. And is that for a full week?'],
    ['F','A week would be lovely, but it’s a bit much for us this year. Could we do four nights?'],
    ['M','I’m sorry, in July we have a minimum stay of five.'],
    ['F','Oh, I see. Well, five nights it is, then.'],
    ['M','OK. Now, let me see what would suit you. Everybody asks about Orchard Cottage, but that’s closed for repairs until the autumn. For a group of five I’ve got Rose Cottage, which is up in the village. It’s got a big garden, but the third bedroom’s rather small. Or there’s Harbour Cottage. That one’s right on the seafront, and all the bedrooms are a good size.'],
    ['F','Mm. The garden sounds nice, but my mother’s coming with us, and she’ll need a proper bedroom. And the children just want to be near the water, really.'],
    ['M','So shall I put you down for the one on the seafront?'],
    ['F','Yes, please. I think that’s the one for us.'],
    ['M','Good choice. So, let me tell you about the price. In July it’s normally a hundred and forty-five pounds a night.'],
    ['F','Oh! That’s more than I was expecting. I’m sure it said a hundred and ten on the website.'],
    ['M','That’s the spring price, I’m afraid. But we do have an offer on at the moment. If you book before the end of this month, it comes down to a hundred and twenty-five.'],
    ['F','A hundred and twenty-five a night. OK, that’s better. I’ll book it now, then. Do I have to pay for everything today?'],
    ['M','No, no, just a deposit. It used to be twenty per cent, but it’s gone up to thirty now. The rest is due four weeks before you arrive.'],
    ['F','Right. I can do that by card. Now, my youngest is only eleven months old. Do you have any baby things?'],
    ['M','We do. There’s a high chair in the kitchen already. We put one in every cottage. I can also arrange a stair gate or a cot, but you have to ask for those in advance.'],
    ['F','I don’t think we need a stair gate. We’ll just keep an eye on her. But yes, could you put a cot in for us, please?'],
    ['M','No problem, and there’s no charge for that. I’ll add it to the booking.'],
    ['F','Thank you. And what should we bring with us? Do we need sheets, and things for the kitchen?'],
    ['M','No, the beds will all be made up for you, and you’ll find tea, coffee and washing-up liquid in the kitchen. The one thing we don’t provide is towels, so you’ll need to pack those.'],
    ['F','OK, I’d better write that down, or I’ll forget. And how do we get in? Does somebody meet us there?'],
    ['M','Not any more. You just pick up the keys yourself. People used to get them from the post office, but that’s closed down now, so we leave them at the bakery. It’s two doors along from the cottage, and it’s open until six.'],
    ['F','Oh, that’ll be handy for breakfast, too. But what if we’re late? The traffic can be awful on a Saturday.'],
    ['M','Just give us a ring. There’s always somebody here until nine.'],
    ['F','Perfect. Oh, one last thing. Could we bring our dog?'],
    ['M','I’m sorry, we don’t take pets in that cottage. It’s only Rose Cottage where they’re allowed.'],
    ['F','Never mind. My neighbour did say she’d look after him. So, shall I give you my card number?'],
    ['M','Yes, please.']
  ]
},
{
  title: 'Part 2',
  intro: 'You will hear a librarian giving a talk to new members of a public library. First, you have some time to look at questions 11 to 15.',
  intro2: 'Before you hear the rest of the talk, you have some time to look at questions 16 to 20.',
  split: 7,
  groups: [
    { type: 'mcq', from: 11, to: 15, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:11, q:'The library building was first used as', o:['a railway station.','a theatre.','a bank.']},
      {n:12, q:'How long can new members keep the books they borrow?', o:['two weeks','three weeks','four weeks']},
      {n:13, q:'A member will not be able to renew a book if', o:['it has been renewed several times already.','it should have been returned the day before.','another member has asked for it.']},
      {n:14, q:'Which of these is now free for members?', o:['printing documents','reserving books','using a meeting room']},
      {n:15, q:'What will the library introduce this autumn?', o:['a film club','longer opening hours','a café']}
    ]},
    { type: 'match', from: 16, to: 20, instructions: 'Label the plan below. Write the correct letter, A–H, next to questions 16–20.',
      svg: '<svg viewBox="0 0 340 372" role="img" aria-label="Plan of the ground floor of Westbrook Library" style="display:block;width:100%;max-width:440px;height:auto;margin:0 auto 14px" font-family="Arial, sans-serif" fill="#111827"><text x="170" y="17" text-anchor="middle" font-size="15" font-weight="700">Westbrook Library: ground floor</text><g fill="#fff" stroke="#374151" stroke-width="2"><rect x="10" y="30" width="320" height="300"/><rect x="10" y="30" width="95" height="100"/><rect x="10" y="130" width="95" height="100"/><rect x="10" y="230" width="95" height="100"/><rect x="235" y="30" width="95" height="100"/><rect x="235" y="130" width="95" height="100"/><rect x="235" y="230" width="95" height="100"/></g><rect x="117" y="32" width="106" height="44" fill="#E5E7EB" stroke="#374151"/><path d="M130 32v44M143 32v44M197 32v44M210 32v44" stroke="#9CA3AF"/><text x="170" y="60" text-anchor="middle" font-size="15">Stairs</text><rect x="125" y="92" width="90" height="50" fill="#fff" stroke="#374151" stroke-dasharray="5 4"/><rect x="122" y="164" width="96" height="34" rx="6" fill="#E5E7EB" stroke="#374151"/><text x="170" y="187" text-anchor="middle" font-size="15">Help desk</text><rect x="190" y="268" width="40" height="50" fill="#fff" stroke="#374151" stroke-dasharray="5 4"/><path d="M145 330h40" stroke="#fff" stroke-width="5"/><path d="M165 350v-28m-7 8l7-9 7 9" fill="none" stroke="#111827" stroke-width="2"/><text x="165" y="367" text-anchor="middle" font-size="15">Entrance</text><g font-size="22" font-weight="700" text-anchor="middle"><text x="57" y="288">A</text><text x="57" y="188">B</text><text x="57" y="88">C</text><text x="170" y="125">D</text><text x="282" y="88">E</text><text x="282" y="188">F</text><text x="282" y="288">G</text><text x="210" y="301">H</text></g></svg>',
      letters:'ABCDEFGH',
      items: [{n:16,q:'self-service machines'},{n:17,q:'newspapers and magazines'},{n:18,q:'children’s section'},{n:19,q:'lockers'},{n:20,q:'local history room'}] }
  ],
  answers: {11:'C',12:'B',13:'C',14:'B',15:'A',16:'H',17:'D',18:'C',19:'A',20:'F'},
  explain: {
    11: 'People guess it was a theatre, and the station was across the road. It opened in 1890 as a bank.',
    12: 'Two weeks was the rule until last year, and four weeks is for people who have been members for a year. New members get three.',
    13: 'You can renew many times, and even when a book is late. The system only refuses when somebody else is waiting for the book.',
    14: 'Printing and meeting rooms still cost money. Reserving a book used to cost fifty pence, but it has been free since January.',
    15: 'There is no space for a café and no money for Sunday opening. The film club starts this autumn.',
    16: 'They are in the hall itself, just inside the entrance on the right, before the help desk. Room G is next to them, but it is for staff.',
    17: 'They are in the open space between the help desk and the stairs, which is D.',
    18: 'It used to be the first room on the left (A), but it has moved to the far left corner next to the stairs, C.',
    19: 'The lockers are in the old children’s room, the one nearest the entrance on the left, which is A.',
    20: 'It is the room between the staff room (G) and the silent study room (E), across from the help desk, so it is F.'
  },
  script: [
    ['M','Good morning, everyone, and welcome to Westbrook Library. My name’s Daniel, and I’m one of the librarians here. For the next few minutes I’m going to explain how everything works, and then I’ll tell you where things are, so that you don’t get lost on your first visit.'],
    ['M','Let me start with the building, because people always ask. You’ve probably noticed the wide staircase and the gold paint on the ceiling, and most visitors guess that this was once a theatre. Others have heard that it was the old railway station, but that was actually across the road.'],
    ['M','In fact, it opened in eighteen ninety as a bank. The steel door of the old safe is still down in the basement, and if you ask one of us nicely, we’ll take you down to see it.'],
    ['M','Now, borrowing. You can take out up to ten items at a time. Until last year, everybody had just two weeks to read them, and a lot of people told us that wasn’t long enough, so new members now get three. Once you’ve been with us for a full year, that goes up to four, so that’s something to look forward to.'],
    ['M','If you haven’t finished a book, you can renew it online or by phone. You can do that as many times as you like, and even if the book’s a day or two late, the system will still let you. The only time it’ll say no is when somebody else is waiting for the same book.'],
    ['M','A few words about money. Printing costs ten pence a page, and if you’d like a meeting room for your book group or your business, that’s five pounds an hour. We used to charge fifty pence to reserve a book as well, but I’m happy to say that since January you haven’t had to pay anything for that.'],
    ['M','We’re always trying to improve things. Last spring we asked members what they’d like to see here, and the top answer was a café. We’d love one, too, but there simply isn’t the space. Plenty of you wanted us to open on Sundays, but the council can’t pay for the extra staff. What we are going to do, starting this autumn, is run a film club, once a month, on a big screen upstairs.'],
    ['M','Right, let’s have a look at the plan of the ground floor, which you’ll find in your welcome pack. We’re standing at the entrance, at the bottom of the plan. Straight ahead of us, in the middle of the hall, is the help desk, and at the far end, at the top of the plan, are the stairs.'],
    ['M','The first thing you’ll need is the self-service machines, where you borrow and return your books. They’re not in a separate room. You’ll see them in the hall itself, just inside the entrance, on your right, before you get to the help desk.'],
    ['M','If you’ve only got ten minutes, and you’d like to sit down with a newspaper or a magazine, keep walking. Go past the help desk, and you’ll find them on some low tables in the open space between the desk and the stairs. It’s a lovely bright spot, because there’s a glass roof above it.'],
    ['M','Now, the children’s section. If you came here years ago, you may remember it as the first room on the left, but it got much too small. These days it’s in the far corner on the left-hand side, right next to the stairs. We like it there, because the noise doesn’t disturb anybody.'],
    ['M','So what happened to the old children’s room, the one nearest the entrance? Well, that’s where we’ve put the lockers, so you can leave your coat and bags there while you work. You’ll need a one pound coin, which you get back at the end. The next room along on that side, the middle one, is a meeting room, so please don’t walk in by mistake.'],
    ['M','Finally, the rooms on the right-hand side. The one nearest the entrance is for staff only, and the one in the far corner, by the stairs, is our silent study room. The local history room is the one in between, just across from the help desk. It’s full of old maps, photographs and letters, and it’s well worth a visit.'],
    ['M','So, that’s everything from me. Have a good look round, and if you’ve got any questions, come and find me at the help desk. I’ll be there until twelve o’clock. Thank you all for coming, and I hope you enjoy using the library.']
  ]
},
{
  title: 'Part 3',
  intro: 'You will hear a geography student called Hannah talking to her tutor, Dr Lewis, about a report on a river field trip. First, you have some time to look at questions 21 to 25.',
  intro2: 'Before you hear the rest of the conversation, you have some time to look at questions 26 to 30.',
  split: 23,
  groups: [
    { type: 'multi', from: 21, to: 22, instructions: 'Choose TWO letters, A–E.', q: 'Which TWO problems did Hannah’s group have on the day of the field trip?',
      o: ['It rained heavily.','Some of their equipment was missing.','The river was too deep to work in.','They reached the last site too late.','One student was too ill to take part.'] },
    { type: 'mcq', from: 23, to: 25, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:23, q:'What did Hannah find most surprising?', o:['how fast the water was moving','how much of the river bank had disappeared','how the size of the stones changed']},
      {n:24, q:'Dr Lewis says that last year’s results were different because the students', o:['measured the river in other places.','used another type of equipment.','went at another time of year.']},
      {n:25, q:'What does Dr Lewis advise Hannah to do about the third site?', o:['use measurements from another group','go back and measure it again','leave it out of the report']}
    ]},
    { type: 'match', from: 26, to: 30, instructions: 'What does Dr Lewis say about each section of the draft report? Choose FIVE answers from the box and write the correct letter, A–G, next to questions 26–30.',
      box: ['A  It does not give enough detail.','B  It should be in a different position.','C  It needs to say where an idea came from.','D  It contains wrong figures.','E  It repeats another section.','F  It is difficult to follow.','G  It is written in the wrong style.'], letters:'ABCDEFG',
      items: [{n:26,q:'Introduction'},{n:27,q:'Literature review'},{n:28,q:'Methods'},{n:29,q:'Results'},{n:30,q:'Discussion'}] }
  ],
  answers: {21:'B',22:'D',23:'B',24:'C',25:'A',26:'G',27:'B',28:'A',29:'D',30:'C'},
  explain: {
    21: 'Half the measuring poles were not in the bag (B). The weather stayed dry and the water only came up to their knees.',
    22: 'It was nearly dark when they got to the third site (D). Sam only had a cold and did as much as everybody else.',
    23: 'She expected the fast water and the smaller stones. What she could not believe was that nearly two metres of the bank had gone.',
    24: 'The equipment and the three sites were the same. Last year’s group went in September after a dry summer, not in March.',
    25: 'He is against going back and against taking the site out. He tells her to ask Priya’s group for their full set of numbers.',
    26: 'The length is fine, but it sounds like a message to a friend. A report has to be more formal.',
    27: 'The sources are named and it is easy to follow, but it is after the methods. It should come straight after the introduction.',
    28: 'What is there is correct, but it is only half a page. It does not say how many measurements they took or how far apart.',
    29: 'The order is sensible, but the average depth is higher than the deepest measurement, so the calculations are wrong.',
    30: 'Ben thinks it repeats the results, but Dr Lewis disagrees. He wants to know which book or article a statement comes from.'
  },
  script: [
    ['F','Hi, Dr Lewis. Is this still a good time? I wanted to talk about our group’s report on the river field trip.'],
    ['M','Yes, come in, Hannah. I’ve got your draft here. But first, tell me about the day itself. I heard it didn’t go very smoothly.'],
    ['F','Well, no. I mean, the forecast was awful, so we’d all packed waterproofs, but in the end it stayed dry all day.'],
    ['M','That was lucky.'],
    ['F','It was. And I’d been worried about getting into the water, because you’d warned us it could be quite deep, but it hardly came up to our knees. So that was fine, too.'],
    ['M','So what did go wrong?'],
    ['F','Well, when we opened the kit bag, half the measuring poles weren’t there. Somebody must have left them in the lab. We had to borrow some from another group.'],
    ['M','Ah. That must have cost you some time.'],
    ['F','About an hour, yes. And after that we were behind all day. By the time we got to the third site it was nearly dark, so we only managed half the measurements there.'],
    ['M','I did wonder why there were so few numbers for that one. And was Sam all right? Somebody told me he was ill.'],
    ['F','Oh, he just had a bit of a cold. He did as much as everybody else.'],
    ['M','Good. So, what about your findings? Was there anything you weren’t expecting?'],
    ['F','Mm. Not the speed of the water. It was fast, but after all that rain in February we knew it would be. And the stones got smaller as we went downstream, which is just what the textbook says. What I couldn’t believe was the bank. At the second site, nearly two metres of it had gone since the last map was made.'],
    ['M','Yes, that’s quite something. Now, I compared your figures for the flow of the river with the ones from last year’s students, and yours are almost double.'],
    ['F','I saw that. I thought perhaps they’d had different equipment.'],
    ['M','No, it’s exactly the same equipment. And it’s the same three sites, because I chose them myself. But that group went out in September, at the end of a very dry summer. You were there in March, when the river had been full for weeks.'],
    ['F','Of course. I should have thought of that. We ought to say so in the report.'],
    ['M','You should. Now, what are you going to do about the third site? You can’t really draw any conclusions from half a set of measurements.'],
    ['F','I know. We thought we could go back next weekend and do it again.'],
    ['M','I wouldn’t. The river will have changed by now, so your new figures wouldn’t match the old ones.'],
    ['F','Then maybe we should just take that site out?'],
    ['M','That would be a pity. It’s the most interesting of the three. Look, Priya’s group was there on the same day, and they’ve got a full set of numbers. Ask if you can have theirs, and explain in the report where they came from.'],
    ['F','Oh, are we allowed to do that? That’s brilliant. I’ll message her tonight.'],
    ['M','Good. Right, let’s go through the draft, section by section, starting with the introduction.'],
    ['F','I was afraid that was too short. It’s only about two hundred words.'],
    ['M','No, that’s plenty for an introduction. It’s the way it’s written. You say, we had a great day out and got really cold feet. It sounds like a message to a friend. A report has to be more formal than that.'],
    ['F','Oh dear. Yes, Sam wrote that bit. I’ll change it. And the literature review? I spent ages on that.'],
    ['M','It shows. You’ve read widely, you’ve named all your sources, and it’s easy to follow. The only thing is, you’ve put it after the methods. The reader needs that background first, so it ought to come straight after the introduction.'],
    ['F','OK, so I just swap them round.'],
    ['M','Yes. Now, the methods. Hmm. This is the section I was least happy with.'],
    ['F','Really? Did we get something wrong?'],
    ['M','No, what’s there is correct. But it’s half a page, Hannah. You don’t say how many measurements you took, or how far apart they were. Somebody else should be able to read this and repeat exactly what you did.'],
    ['F','Right. So there’s a lot to add there.'],
    ['M','There is. Then the results. I like the tables, and you’ve put them in a sensible order. But look at this one, for the second site. You’ve got an average depth of sixty centimetres, but your deepest measurement was only fifty-four.'],
    ['F','Oh no. That’s impossible, isn’t it?'],
    ['M','I’m afraid so. And there’s something similar in the next table, so go through all your calculations again.'],
    ['F','I will. What about the discussion? Ben thought it just said the same things as the results all over again.'],
    ['M','I don’t agree with him. You do explain what the results mean, and that’s the whole point of a discussion. No, what worried me was one sentence. You write that most small rivers behave in this way. Well, who says so? You need to tell us which book or article that’s from.'],
    ['F','I think it was in one of the journals you gave us. I’ll find it and put the details in.'],
    ['M','Good. The conclusion’s fine, so leave that as it is. Can you finish it by Monday?'],
    ['F','Yes, no problem. Thank you.']
  ]
},
{
  title: 'Part 4',
  intro: 'You will hear part of a lecture about the history of colours used in art and clothing. First, you have some time to look at questions 31 to 40.',
  groups: [{
    type: 'gap', from: 31, to: 40,
    instructions: 'Complete the notes below. Write ONE WORD ONLY for each answer.',
    html: '<h4>A history of colour</h4><p><b>Early colours</b></p><ul><li>ochre: at one site in South Africa it was stored in large [[31]]</li><li>Egyptian blue: made by heating [[32]] with copper and lime</li><li>purple from sea snails: workshops were not near homes because of the [[33]]</li></ul><p><b>Expensive colours</b></p><ul><li>ultramarine: the amount an artist had to use was often stated in a [[34]]</li><li>red from Mexico: came from insects that live on a type of [[35]]</li></ul><p><b>Discoveries made by accident</b></p><ul><li>Prussian blue: its inventor was trying to make the colour [[36]]</li><li>mauve: William Perkin was trying to make a [[37]] for malaria</li><li>mauve was made from tar, which [[38]] companies had too much of</li></ul><p><b>More recent changes</b></p><ul><li>metal paint tubes allowed artists to work [[39]] all day</li><li>a new blue found in 2009 could be used on [[40]] because it reflects heat</li></ul>'
  }],
  answers: {31:['shells','shell'],32:['sand'],33:['smell','smells'],34:['contract','contracts'],35:['cactus'],36:['red'],37:['medicine'],38:['gas'],39:['outdoors','outside'],40:['roofs','roof','rooftops']},
  explain: {
    31: 'The ochre in the South African cave was crushed, mixed and then “kept in large shells”.',
    32: 'The Egyptians “took sand, added copper and lime, and heated the mixture”.',
    33: 'The first problem was the number of snails. The workshops were outside the town because of the second problem, the smell.',
    34: 'The customer and the painter signed a contract, which often said how much ultramarine to use.',
    35: 'Buyers thought the dye was a seed, but it was made from insects which live on a cactus.',
    36: 'The Berlin colour maker wanted a batch of red. He got dark blue because one ingredient was not pure.',
    37: 'He was trying to make quinine, which the speaker describes as a medicine for malaria.',
    38: 'Gas for city lights was made from coal, and the gas companies had a lot of tar left over.',
    39: 'Before tubes, artists mixed paint in the studio. With tubes they could work outdoors for the whole day.',
    40: 'The scientists were studying electronics, but the suggested use is on roofs, to keep buildings cool.'
  },
  script: [
    ['F','Good morning, everybody. In this series of lectures we’ve been looking at materials that changed the way people live, and today I’d like to talk about colour. I don’t mean the science of light. I mean the actual substances that people have used to paint walls, dye cloth and make pictures. It’s a story full of trade, secrets and quite a few accidents.'],
    ['F','Let’s begin with the oldest colours. For most of human history, people used what they could dig out of the ground, especially ochre, which is a kind of earth that contains iron. It gives you reds, browns and yellows.'],
    ['F','In a cave on the coast of South Africa, archaeologists have found what looks like a small workshop, about a hundred thousand years old. The ochre had been crushed, mixed with other things, and then kept in large shells. So those are some of the earliest paint pots that we know of.'],
    ['F','Blue was much harder, because there’s very little blue in nature that you can simply pick up and use. The ancient Egyptians solved that problem more than four thousand years ago by making their own. They took sand, added copper and lime, and heated the mixture to a very high temperature. The result is usually described as the first artificial colour in the world.'],
    ['F','If blue was difficult, purple was extraordinary. On the coast of the eastern Mediterranean, people discovered that certain sea snails produced a liquid that turned purple in the light. One trouble was the quantity. It took thousands of snails to colour a single piece of clothing, so only the very rich could wear it.'],
    ['F','The other trouble was the smell. It was so bad that the workshops were normally built outside the town, well away from the houses. One ancient writer even said that it made the city of Tyre, which was famous for its purple cloth, an unpleasant place to live.'],
    ['F','Let’s move on to Europe in the fifteenth century, when the most valuable colour was ultramarine. It was made from a blue stone which came all the way from mines in what is now Afghanistan, and at times it cost more than gold.'],
    ['F','So an artist couldn’t simply decide to use it. The customer and the painter would sign a contract, and it often said exactly how much ultramarine there had to be in the picture.'],
    ['F','Then there was red. In the sixteenth century, Spanish ships began to bring home a brilliant red dye from Mexico. It sold for enormous sums, but for a long time buyers in other countries argued about what it was.'],
    ['F','Many were sure it was some kind of seed. In fact, it was made from tiny insects, which live on a cactus. The Spanish knew this, of course, but they were careful not to tell their competitors.'],
    ['F','Now, I mentioned accidents. In Berlin, in the first years of the eighteenth century, a colour maker was preparing a batch of red. One of his ingredients wasn’t pure, and to his surprise, what he got was a deep, dark blue. We call it Prussian blue. It was far cheaper than ultramarine, and in the following century it was even used by artists in Japan.'],
    ['F','A more famous accident took place in London in eighteen fifty-six. William Perkin was a chemistry student, only eighteen years old. He was working at home during the holidays, trying to make quinine, which was an important medicine for malaria. The experiment failed, and left him with a dirty black substance. But when he tried to clean it off, he noticed that it turned purple, and that it coloured silk beautifully.'],
    ['F','He left college, against the advice of his professor, and opened a factory. Within a few years his new colour, mauve, was the height of fashion.'],
    ['F','What’s interesting is what he made it from. It was coal tar, a thick black waste product. In those days, city streets were lit by gas, which was made from coal, and the gas companies had so much tar left over that they hardly knew what to do with it. So a colour that only the rich had been able to wear was now made from rubbish.'],
    ['F','Some years before that, there’d been another important change, which had nothing to do with the colours themselves. In eighteen forty-one, an American painter invented the metal paint tube. Until then, oil paint had dried out quickly, so artists usually mixed it fresh in the studio.'],
    ['F','With tubes, they could put their colours in a bag and work outdoors for the whole day. Many of the famous landscapes of the later nineteenth century would have been much harder to paint without it.'],
    ['F','And the story isn’t over. In two thousand and nine, chemists at a university in the United States were testing materials for use in electronics, when one of their samples came out of the oven bright blue. It doesn’t fade, and it has another useful quality, which is that it reflects a lot of heat. So one suggestion is to put it on roofs, to help keep buildings cool in hot countries.'],
    ['F','So, to sum up, new colours have come from trade, from chemistry, and very often from somebody looking carefully at a mistake. Next week, we’ll do the same for glass.']
  ]
}
]},

/* ============================ READING: ACADEMIC ============================ */
readingA: { passages: [
{
  title: 'Reading Passage 1',
  heading: 'The hidden network beneath the forest',
  text: '<p>To a visitor, a forest is a collection of trunks, branches and leaves. Much of its life, however, goes on out of sight. In the soil under the trees, most roots are joined to the fine threads of fungi, the group of living things that includes mushrooms and moulds. The German botanist Albert Bernhard Frank gave this partnership its scientific name, mycorrhiza, in 1885, from the Greek words for “fungus” and “root”. Frank had not set out to study trees at all. He had been asked to find a way of farming truffles, a costly kind of underground fungus eaten as a delicacy. He never managed it, but while digging he noticed that the tips of healthy tree roots were wrapped in a thin coat of fungus, and that the trees did not seem to suffer from it.</p>' +
    '<p>We now know that both sides gain from the arrangement. Fungi cannot make their own food, so they take sugars that the tree has produced from sunlight. In exchange, their threads, which are far thinner than the finest root, reach into tiny spaces in the soil and bring back water, nitrogen and phosphorus. More than four-fifths of all land plants are thought to have a relationship of this kind. It is also extremely old. Fossils from Scotland show fungi living inside plants about 400 million years ago, at a time when those plants had not yet developed true roots. Some scientists believe that plants could not have moved from water to land without this help.</p>' +
    '<p>The idea that fungi might also link one tree with another became widely known in 1997, when the Canadian ecologist Suzanne Simard and her colleagues published the results of an experiment in the forests of British Columbia. They planted young birch and fir trees close together, covered them with plastic bags, and gave each species a different form of carbon that could be traced. When the trees were tested later, carbon from the birch was found in the fir, and carbon from the fir was found in the birch. Overall, the fir gained more than it gave, especially when it was growing in shade. Cedar trees planted nearby, which depend on a different type of fungus, took up only a small amount. At that time, birch was often cleared from land where fir was being grown for timber, because it was seen as a competitor.</p>' +
    '<p>The journal that published the study put the words “wood-wide web” on its cover, and the phrase was soon known around the world. Simard later used the name “mother trees” for the largest and best-connected trees in a forest. Books, films and newspaper articles went further, describing forests in which parents feed their children and neighbours warn one another about insect attacks. There is some evidence that warnings can travel in this way, but the experiment that is most often mentioned was carried out with bean plants growing in pots, not with trees.</p>' +
    '<p>In 2023, three researchers who had themselves spent many years working on forest fungi decided to check these claims against the published evidence. They found that such networks had been mapped in very few forests, and that the benefits to young trees were much less certain than most people believed. For the most popular idea of all, that old trees choose to send food to their own offspring, they could find no support from studies done in real forests. They also pointed out that scientists were partly to blame, since many had described earlier experiments as if they had proved more than they did. Simard has continued to defend her conclusions, and the discussion is still going on.</p>' +
    '<p>One reason for the disagreement is that the subject is so difficult to study. The threads cannot be seen without digging, and digging breaks them. Even when carbon is shown to have moved from one tree to another, it may not have travelled through a fungus. Roots release carbon into the soil, where other roots can absorb it, and some also escapes into the air, where leaves may take it in. To separate these possibilities, researchers often plant seedlings inside bags made of very fine mesh, which lets the fungal threads pass through but keeps roots out. The results have been mixed. In some experiments the seedlings with access to a network grew better, in others they grew worse, and in many there was no clear difference.</p>' +
    '<p>Nobody doubts, however, that the fungi themselves matter. When a forest is cut down completely, many species of fungus disappear from the soil with the trees that fed them, and heavy vehicles do further harm by pressing the ground so hard that air and water cannot enter it. Foresters in several countries now leave groups of mature trees standing when they harvest timber, partly so that the fungi have somewhere to survive. Some nurseries also add suitable fungi to the soil in which young trees are raised, so that the partnership has already begun before planting day. Whatever is finally decided about messages and mothers, it seems that a tree is rarely as independent as it looks.</p>',
  groups: [
    { type: 'tfng', from: 1, to: 7, instructions: 'Do the following statements agree with the information given in Reading Passage 1? Choose TRUE if the statement agrees with the information, FALSE if the statement contradicts the information, or NOT GIVEN if there is no information on this.', items: [
      {n:1,q:'Frank noticed the link between roots and fungi while he was working on a different problem.'},
      {n:2,q:'When plants first lived in partnership with fungi, their roots were already well developed.'},
      {n:3,q:'In the 1997 experiment, carbon moved in only one direction between the two kinds of tree.'},
      {n:4,q:'After the 1997 study, timber companies stopped removing birch trees from their land.'},
      {n:5,q:'The best-known experiment on insect warnings used young forest trees.'},
      {n:6,q:'The authors of the 2023 review already had experience of research into fungi in forests.'},
      {n:7,q:'Most of the studies examined in the 2023 review had been carried out in Canada.'}
    ]},
    { type: 'gap', from: 8, to: 13, instructions: 'Complete the notes below. Choose ONE WORD ONLY from the passage for each answer.',
      html: '<h4>Studying and protecting forest fungi</h4><p><b>Why research is difficult</b></p><ul><li>the fungal threads are broken by [[8]]</li><li>carbon may also reach other trees through the soil or the [[9]]</li><li>bags made of [[10]] are used to block roots but not fungi</li></ul><p><b>What damages fungi</b></p><ul><li>the removal of all the trees</li><li>soil being pressed down by heavy [[11]]</li></ul><p><b>What can be done</b></p><ul><li>some [[12]] trees are not cut when timber is harvested</li><li>fungi are put into the soil used by [[13]] before young trees are planted out</li></ul>' }
  ]
},
{
  title: 'Reading Passage 2',
  heading: 'The box that changed the world',
  text: '<p><b>A</b> Stand beside a motorway or a railway line almost anywhere in the world and before long you will see one: a plain steel box, usually about twelve metres long, with a set of doors at one end and a number painted on its side. The shipping container has no engine, no moving parts apart from its doors, and nothing about it to admire. Few of the people who pass it could say when it first appeared or who was responsible for it. Yet a large share of what is in their homes, from the television to the trainers by the front door, will have spent several weeks inside one.</p>' +
    '<p><b>B</b> Before the 1950s, most goods crossed the sea as separate items. Sacks of coffee, barrels of oil and wooden cases of machinery arrived at the dock by truck or train, were unloaded into a warehouse, and were then carried or lifted on board one at a time, to be packed by hand into the curved spaces below deck. At the other end, the whole process was repeated in reverse. A cargo ship could easily spend as long tied up in port as it did at sea, and on many routes the work done at the two ends of the journey cost more than the voyage itself. Breakages were common, and so was theft.</p>' +
    '<p><b>C</b> The person usually given credit for ending this system knew little about ships. Malcom McLean had built up a large trucking business in the southern United States, and he was tired of paying for his vehicles to stand in line at the docks. His solution was to move the whole load, still in its box, from truck to ship. As American rules did not allow a road transport firm to own a shipping line as well, he sold the first in order to buy the second. In April 1956 an old oil tanker, the Ideal X, which had been fitted with a special deck, left New Jersey for Texas carrying 58 metal boxes. When the figures were added up, loading had cost less than 16 cents a ton, compared with almost six dollars for loose cargo.</p>' +
    '<p><b>D</b> Others soon copied the idea, but each did so in its own way. McLean soon settled on boxes 35 feet long, because that was the greatest length allowed on the roads his trucks used, while a company sailing to Hawaii preferred 24 feet, which suited the goods it carried. A box belonging to one line could not be stacked on, or lifted by, the equipment of another. International talks began in 1961 and dragged on for most of the decade. The lengths that were finally agreed, including 20 and 40 feet, matched the boxes of neither pioneer. What McLean did contribute was the strong fitting at each corner that allows containers to be locked together. His company held the rights to the design, but he agreed to let the whole industry use it without payment.</p>' +
    '<p><b>E</b> For the men who had always loaded and unloaded ships, the new method was a threat, since a container could be moved by a crane and a small team in a few minutes. In some places they resisted it. At Tilbury, on the river Thames, a dispute kept a new container terminal from opening fully until 1970. Elsewhere, a bargain was struck. On the Pacific coast of the United States, the dockers’ union decided as early as 1960 that machines could not be stopped for ever. It accepted them, and in return the employers paid into a fund which guaranteed wages and helped older workers to retire early. Within twenty years, a job that had supported whole districts of many port cities had almost vanished.</p>' +
    '<p><b>F</b> The cities changed too. Containers need deep water, good road and rail connections and, above all, a great deal of flat land where thousands of boxes can wait. The old docks in the centre of London and New York had none to spare. Their trade moved to new sites down the river or across the bay, and the factories which had once stood close by, in order to be near the ships, no longer had any reason to stay. Other places seized the chance. Rotterdam and Singapore invested heavily, and Felixstowe, a minor harbour on the east coast of England, became the busiest container port in the country.</p>' +
    '<p><b>G</b> Just how much of the growth in world trade should be put down to a steel box is still argued over. One well-known study of industrialised countries concluded that containers had done more to increase trade between them than the trade agreements of the same period. Economists who have looked at what customers were actually charged are more cautious. Prices for sea transport did not fall as sharply as might be expected, partly because fuel became so expensive in the 1970s. In their view the real gains were speed and reliability. Once a factory could be confident that parts would arrive on a certain day, it no longer had to fill a warehouse with spare ones, and it could buy them from the other side of the world.</p>',
  groups: [
    { type: 'headings', from: 14, to: 20, instructions: 'Reading Passage 2 has seven paragraphs, A–G. Choose the correct heading for each paragraph from the list of headings below.',
      list: ['i  Agreement on a common design','ii  Safer working conditions for sailors','iii  A slow and costly way to move goods','iv  How ports won or lost business','v  An object that most people overlook','vi  Different ways of explaining an economic change','vii  An outsider’s successful experiment','viii  The effect of shipping on the environment','ix  Two responses to the loss of traditional work'],
      items: [{n:14,q:'Paragraph A'},{n:15,q:'Paragraph B'},{n:16,q:'Paragraph C'},{n:17,q:'Paragraph D'},{n:18,q:'Paragraph E'},{n:19,q:'Paragraph F'},{n:20,q:'Paragraph G'}] },
    { type: 'multi', from: 21, to: 22, instructions: 'Choose TWO letters, A–E.', q: 'Which TWO of the following statements are true of Malcom McLean?',
      o: ['He gave up one business so that he could run another.','He had a new ship built to carry his containers.','He chose the length of his boxes to suit a particular cargo.','He allowed his competitors to use a design that he controlled.','His containers became the standard size for the industry.'] },
    { type: 'gap', from: 23, to: 26, instructions: 'Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.',
      html: '<h4>The effects of the container</h4><p>Dock work changed completely. On the Pacific coast of the United States, dockers agreed to work with machines, and in exchange a special [[23]] protected their income. Many old docks in city centres lost their trade because they did not have enough [[24]] for storing boxes, and [[25]] that had been built near the docks moved away as well. Some economists believe that lower prices were not the main benefit. They say that customers gained more from faster transport and from its [[26]], which meant that fewer parts had to be kept in store.</p>' }
  ]
},
{
  title: 'Reading Passage 3',
  heading: 'Why we put things off',
  text: '<p>Few human weaknesses have inspired as much advice as procrastination. For generations it was treated as a fault of character, and more recently as a failure of organisation, to be cured by better diaries, stricter lists and, in our own time, an endless supply of planning apps. The persistence of the problem ought to have made us suspicious. No generation has ever been better equipped to manage its hours, and yet, according to surveys in several countries, roughly one adult in five still describes delay as a constant feature of their life. If ignorance of planning were really the cause, one would expect the cure to have worked by now.</p>' +
    '<p>It helps to be clear about what the word means. Not every delay deserves the name. A manager who postpones a decision until the sales figures arrive is being prudent, and a parent who abandons a report to collect a sick child has simply put first things first. Researchers generally reserve the term for something stranger: a voluntary delay by a person who fully expects to be worse off because of it. This is what makes procrastination so puzzling, and what makes most lectures on the subject so useless. The person being lectured already agrees with every word.</p>' +
    '<p>Why, then, do we do it? The most convincing answer of recent years comes from psychologists such as Tim Pychyl and Fuschia Sirois, who argue that procrastination is less about managing time than about managing mood. A tax form is boring; an unfinished essay makes its author feel stupid. Turning away from such a task brings instant relief, and because relief is pleasant, the mind learns to turn away again. This account has the great merit of explaining something the older view could not. People who procrastinate are frequently busy. The student who scrubs the kitchen floor on the night before a deadline is hardly avoiding effort; what is being avoided is a feeling.</p>' +
    '<p>A second line of research concerns our relationship with the future. When volunteers in brain-imaging studies are asked to think about themselves in ten years’ time, the pattern of activity tends to resemble the one that appears when they think about other people. It is tempting to conclude that we leave unpleasant jobs to our future selves precisely because we regard them as somebody else. In related experiments, participants who were shown digitally aged pictures of their own faces decided to put more money aside for retirement than those who saw pictures of themselves as they are now. These are intriguing results, but they should be handled with care. Choosing a figure for a pension in a laboratory is a long way from sitting down to an essay on a wet Tuesday, and I know of no good evidence that the effect carries over from one to the other.</p>' +
    '<p>My larger doubt concerns what has happened to the emotional theory as it has travelled from journals to magazines and websites. In its popular form it has become as one-sided as the view it replaced. If every delay is the sign of a troubled heart, then the remedy must be to look inwards, and looking inwards, as anyone who has kept a diary to avoid doing something else will confirm, is itself an excellent way of not working. What drops out of the picture is the situation in which the work has to be done.</p>' +
    '<p>That situation matters a great deal. In one experiment, students were all offered the same small payment for completing a long questionnaire and returning it. Some had to bring it back within five days, others within three weeks, and a third group was given no date at all. One might have expected the people with most time to do best, but the opposite was the case. Those with five days were the most likely to return the questionnaire, and those who could do so whenever they liked were the least likely. Later studies of deadlines have not always found so neat a pattern, and much may depend on the kind of task. Still, the result is hard to explain by character alone. No one’s personality had been altered. Only the arrangement of the work was different.</p>' +
    '<p>None of this means that feelings can be ignored. A study of first-year university students found that those who forgave themselves for putting off their revision before one examination were less likely to delay before the next, apparently because they no longer connected the subject with guilt. Advice that sounds like an excuse for laziness turns out to be practical. It should be noted, however, that the students were forgiving a delay that had already happened. Pardoning oneself in advance is another matter, and most procrastinators need no encouragement to do it.</p>' +
    '<p>Where does this leave us? Universities and employers are quick to complain about people who leave everything to the last minute, but they continue to set large, shapeless tasks with one distant date attached, and then act surprised at the result. Breaking such tasks into stages, each with a date that somebody will notice, would not rescue everyone, and there are people whose difficulties call for professional help. But it would help many, and it would cost very little. We have spent a long time asking what is wrong with the person who delays. It would be more useful to ask what it is about this task, in this place, that makes it so easy to walk away from.</p>',
  groups: [
    { type: 'mcq', from: 27, to: 31, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:27, q:'The writer mentions planning apps in the first paragraph in order to', o:['recommend a modern solution to an old problem.','suggest that a common explanation of procrastination is mistaken.','show that people today have more work than in the past.','criticise the quality of the advice that is available online.']},
      {n:28, q:'According to the second paragraph, procrastination is different from other kinds of delay because the person', o:['has no good information about the task.','is responsible for other people.','refuses to listen to advice.','believes that the delay will do them harm.']},
      {n:29, q:'The writer uses the example of the student in the kitchen to show that procrastinators', o:['may work hard at something else.','are unable to judge how long a task will take.','often feel proud of small achievements.','prefer physical work to mental work.']},
      {n:30, q:'What is the writer’s view of the research using aged pictures?', o:['It was not carried out carefully enough.','It proves that people do not care about the future.','It may tell us little about everyday tasks.','It should be used to help people save money.']},
      {n:31, q:'What did the experiment with the questionnaire show?', o:['People are more careful when they are offered a larger payment.','People may be less likely to finish a task when they have longer to do it.','People do their best work when they have no date to worry about.','People with certain personalities need more frequent deadlines.']}
    ]},
    { type: 'tfng', yn: true, from: 32, to: 36, instructions: 'Do the following statements agree with the claims of the writer in Reading Passage 3? Choose YES if the statement agrees with the claims of the writer, NO if the statement contradicts the claims of the writer, or NOT GIVEN if it is impossible to say what the writer thinks about this.', items: [
      {n:32,q:'The theory based on mood accounts for facts that the time-management theory cannot.'},
      {n:33,q:'Examining your own feelings can become another method of avoiding work.'},
      {n:34,q:'The students who forgave themselves got higher marks in their second examination.'},
      {n:35,q:'It is helpful to forgive yourself for a delay before it takes place.'},
      {n:36,q:'Universities and employers are partly responsible for the delays they complain about.'}
    ]},
    { type: 'match', from: 37, to: 40, instructions: 'Complete each sentence with the correct ending, A–G, below. Write the correct letter, A–G, next to questions 37–40.',
      box: ['A  is as incomplete as the idea that came before it.','B  brings a reward that encourages us to do the same again.','C  tends to be thought of as a different person.','D  can matter as much as the character of the person doing it.','E  is usually a sign of poor organisation.','F  should be left to experts in mental health.','G  becomes less of a problem as people grow older.'], letters:'ABCDEFG',
      items: [{n:37,q:'Escaping from an unpleasant task'},{n:38,q:'The self that we will be in the future'},{n:39,q:'The popular version of the emotional theory'},{n:40,q:'The way in which a piece of work is arranged'}] }
  ]
}
],
answers: {1:'TRUE',2:'FALSE',3:'FALSE',4:'NOT GIVEN',5:'FALSE',6:'TRUE',7:'NOT GIVEN',8:['digging'],9:['air'],10:['mesh'],11:['vehicles'],12:['mature'],13:['nurseries'],
14:'v',15:'iii',16:'vii',17:'i',18:'ix',19:'iv',20:'vi',21:'A',22:'D',23:['fund'],24:['flat land','land'],25:['factories'],26:['reliability'],
27:'B',28:'D',29:'A',30:'C',31:'B',32:'YES',33:'YES',34:'NOT GIVEN',35:'NO',36:'YES',37:'B',38:'C',39:'A',40:'D'},
explain: {
  1: 'Paragraph 1: he “had not set out to study trees at all”. He had been asked to find a way of farming truffles.',
  2: 'Paragraph 2: fungi lived inside plants when “those plants had not yet developed true roots”.',
  3: 'Paragraph 3: carbon from the birch was found in the fir, and carbon from the fir was found in the birch, so it moved both ways.',
  4: 'Paragraph 3 says birch “was often cleared” at that time. It does not say whether companies changed this after the study.',
  5: 'Paragraph 4: it “was carried out with bean plants growing in pots, not with trees”.',
  6: 'Paragraph 5: the three researchers “had themselves spent many years working on forest fungi”.',
  7: 'Paragraph 5 describes what the review found, but it does not say in which countries the studies were done.',
  8: 'Paragraph 6: the threads cannot be seen without digging, “and digging breaks them”.',
  9: 'Paragraph 6: roots release carbon into the soil, and some “also escapes into the air”.',
  10: 'Paragraph 6: the bags are “made of very fine mesh”, which lets fungal threads through but keeps roots out.',
  11: 'Paragraph 7: “heavy vehicles do further harm by pressing the ground so hard” that air and water cannot enter.',
  12: 'Paragraph 7: foresters “leave groups of mature trees standing when they harvest timber”.',
  13: 'Paragraph 7: “Some nurseries also add suitable fungi to the soil in which young trees are raised”.',
  14: 'Paragraph A says there is “nothing about it to admire” and that few people know when it appeared or who was responsible for it.',
  15: 'Paragraph B describes loading “one at a time” and says the work in port could cost “more than the voyage itself”.',
  16: 'Paragraph C is about McLean, who “knew little about ships”, and his first voyage, which made loading far cheaper.',
  17: 'Paragraph D starts with boxes of different sizes and ends with agreed lengths and one corner fitting for the whole industry.',
  18: 'Paragraph E gives two reactions to the threat to dockers’ jobs: in some places “they resisted it”, and elsewhere “a bargain was struck”.',
  19: 'Paragraph F compares old docks that lost their trade with Rotterdam, Singapore and Felixstowe, which “seized the chance”.',
  20: 'Paragraph G says the reason for the growth in trade “is still argued over” and gives the views of different economists.',
  21: 'Paragraph C: he sold his road transport firm “in order to buy” a shipping line (A). The ship was an old tanker, so B is wrong.',
  22: 'Paragraph D: he let “the whole industry use it without payment” (D). His length was set by road rules, and it did not become the standard, so C and E are wrong.',
  23: 'Paragraph E: the employers “paid into a fund which guaranteed wages”.',
  24: 'Paragraph F: containers need “a great deal of flat land”, and the old docks “had none to spare”.',
  25: 'Paragraph F: “the factories which had once stood close by” no longer had a reason to stay.',
  26: 'Paragraph G: “the real gains were speed and reliability”. Faster transport is speed, so the missing word is reliability.',
  27: 'The writer says that if poor planning were the cause, “one would expect the cure to have worked by now”. The apps are not being recommended.',
  28: 'It is a delay by a person who “fully expects to be worse off because of it”. Waiting for information (A) is an example of a sensible delay.',
  29: 'The student is “hardly avoiding effort”, and procrastinators are “frequently busy”. The passage does not compare physical and mental work.',
  30: 'The laboratory choice is “a long way from sitting down to an essay”. The writer says the results need care, not that the study was done badly.',
  31: 'Those with five days were “the most likely to return the questionnaire”, and those with no date were “the least likely”. Everybody was offered the same payment, so A is wrong.',
  32: 'Paragraph 3: this account explains “something the older view could not”.',
  33: 'Paragraph 5: looking inwards “is itself an excellent way of not working”.',
  34: 'Paragraph 7 only says they were “less likely to delay before the next” examination. Their marks are not mentioned.',
  35: 'Paragraph 7: “Pardoning oneself in advance is another matter”, and most procrastinators “need no encouragement to do it”.',
  36: 'Paragraph 8: they set “large, shapeless tasks with one distant date” and then “act surprised at the result”.',
  37: 'Paragraph 3: turning away “brings instant relief”, so “the mind learns to turn away again”.',
  38: 'Paragraph 4: we may regard our future selves “as somebody else”.',
  39: 'Paragraph 5: in its popular form it is “as one-sided as the view it replaced”.',
  40: 'Paragraph 6: nobody’s personality had been changed. “Only the arrangement of the work was different”, but the results changed.'
}
},

/* ============================ READING: GENERAL TRAINING ============================ */
readingG: { passages: [
{
  title: 'Section 1',
  heading: 'Language courses &amp; City Bus Pass',
  text: '<h4>Evening and weekend language courses at Northgate College</h4>' +
    '<p><b>A  Spanish for Travellers</b> Eight Tuesday evenings, £90. For complete beginners who want to manage in hotels, cafés and stations. There is no homework and no test, and everything you need is handed out in class. Please note that the group meets at the town library, not in the main college building.</p>' +
    '<p><b>B  French Conversation</b> Ten Monday evenings, £120. For people who can already hold a simple conversation and want to speak with more confidence. There are never more than eight people in a group. Before we accept your booking, the teacher will phone you for a short chat in French to make sure that the course is right for you.</p>' +
    '<p><b>C  Introduction to Japanese</b> Twelve Wednesday evenings, £150 including the course book. You will learn to introduce yourself, ask for things politely and read the two basic writing systems. Progress depends on practice, so expect about three hours of homework a week.</p>' +
    '<p><b>D  Business English</b> Ten Thursday evenings, £160. Covers emails, meetings and presentations. In the last week you may take an examination that leads to a certificate; the fee for this (£45) is not included in the price. Many employers are willing to pay for the course, and we can send the invoice straight to them.</p>' +
    '<p><b>E  Italian Online</b> Eight weeks, £75. Watch the video lessons whenever you like, then join a live class on Sunday morning. If you cannot be there, a recording is available the next day. No extra homework is set.</p>' +
    '<p><b>F  German Refresher</b> Six Saturday mornings, £85. For anyone who learned German at school and has forgotten most of it. We need at least ten people. If we do not have them by 1 September, the course will not run, and your money will be returned.</p>' +
    '<p><b>How to book</b> All courses begin in the third week of September. Book on our website or at the college reception, which is open until 7 p.m. on weekdays. If your course lasts ten weeks or longer, you may pay in two parts. We cannot give refunds to students who change their minds after the first class.</p>' +
    '<h4>City Bus Pass: what is changing on 1 March</h4>' +
    '<p>Paper bus passes will no longer be sold after 28 February. If you already have one, you may go on using it until the date printed on the front. From 1 March, new passes will be available in two forms: on a smart card or on the City Travel app.</p>' +
    '<p><b>Smart cards</b> cost £3. You will get this back if you return the card undamaged to the Travel Centre in Bridge Street. If you lose your card, we can replace it for £5 and move any remaining credit to the new one, but only if you registered the original card on our website.</p>' +
    '<p><b>The app</b> can be downloaded from the usual app stores. It shows when the next bus will arrive at your stop, and it stores your pass on your phone. You need an internet connection to buy a pass, but not to show it to the driver. Monthly passes are 5% cheaper on the app than on a smart card. Single and day tickets cost the same however you pay. If your phone runs out of power during a journey, you will have to buy a ticket, so please check it before you travel.</p>' +
    '<p><b>Passengers over 65</b> will still travel free after 9.30 a.m. from Monday to Friday and all day at weekends. However, everyone in this group must apply for a new card by 30 April, when the old ones will stop working.</p>' +
    '<p><b>Students</b> in full-time education receive a 30% discount on monthly passes. Bring your student card with you the first time you buy one. Part-time students are not included.</p>' +
    '<p><b>Buying on the bus:</b> drivers will continue to sell single tickets, for cash or by bank card. They do not sell smart cards, which can be bought at the Travel Centre and in more than forty local shops.</p>',
  groups: [
    { type: 'match', from: 1, to: 7, instructions: 'Look at the six language courses, A–F. For which course are the following statements true? Write the correct letter, A–F. You may use any letter more than once.', box: ['A  Spanish for Travellers','B  French Conversation','C  Introduction to Japanese','D  Business English','E  Italian Online','F  German Refresher'], letters:'ABCDEF',
      items: [{n:1,q:'Your level will be checked before you are given a place.'},{n:2,q:'It may be cancelled if not enough people are interested.'},{n:3,q:'You are told roughly how much time you will need for homework.'},{n:4,q:'You will have to pay more if you want to take a test.'},{n:5,q:'You can catch up later on a class that you missed.'},{n:6,q:'The classes take place in a different building from the main college.'},{n:7,q:'The bill can be sent to another person or company.'}] },
    { type: 'tfng', from: 8, to: 14, instructions: 'Do the following statements agree with the information given about the City Bus Pass? Choose TRUE if the statement agrees with the information, FALSE if the statement contradicts the information, or NOT GIVEN if there is no information on this.', items: [
      {n:8,q:'Paper passes that were bought in February will stop working on 1 March.'},
      {n:9,q:'Passengers can get their £3 back if they hand in a smart card in good condition.'},
      {n:10,q:'Anyone who loses a smart card can have it replaced for £5.'},
      {n:11,q:'Passengers must pay a small charge to download the app.'},
      {n:12,q:'Passengers over 65 can travel free at any time on a Sunday.'},
      {n:13,q:'The student discount is larger than it was last year.'},
      {n:14,q:'It will not be possible to get a smart card from a bus driver.'}
    ]}
  ]
},
{
  title: 'Section 2',
  heading: 'Staff parking &amp; First aid at work',
  text: '<h4>Applying for a staff parking permit</h4>' +
    '<p>There are only 140 parking spaces at Kingsway House, so permits are given to staff who meet at least one of these conditions: they live more than ten kilometres from the office; they have a disability or a health condition that makes public transport difficult; or their job regularly requires them to drive during the working day.</p>' +
    '<p>Apply through the staff website by 15 November and attach a copy of your driving licence. If you are applying for health reasons, we also need a letter from your doctor. You no longer have to ask your manager to sign the form. You will receive a decision by email within two weeks. If we have more applications than spaces, people with a disability or a health condition will be considered first, followed by those who drive as part of their job.</p>' +
    '<p>Permits are valid from January to December. They cost £5 a month, which is taken directly from your salary, so there is nothing to pay in advance. If you are going to be away from work for more than four weeks, you can suspend your permit and you will not be charged for that period. Please tell the facilities team at least five working days before you leave.</p>' +
    '<p>We want to encourage people to share cars. Staff who travel with at least two colleagues may use the priority spaces beside the main entrance. All the people sharing the car should be named on a single application. Bicycles and motorcycles do not need a permit and can be left in the covered area behind the building.</p>' +
    '<p>Your permit must be visible on the windscreen at all times. If you have to use another car for a few days, for example while yours is being repaired, reception can give you a temporary permit. We do not clamp cars that are parked without a permit, but the owner will be sent a warning. After three warnings, a member of staff loses their permit for the rest of the year.</p>' +
    '<h4>First aid and accidents at work: a guide for all staff</h4>' +
    '<p><b>Who can help?</b> There are at least two trained first aiders on every floor. Their names and photographs are on the noticeboard next to the lifts, and they wear green badges so that visitors can find them quickly.</p>' +
    '<p><b>Minor injuries</b> For small cuts and burns, use the first-aid kit in the kitchen on your floor. Write down what you have taken on the sheet inside the lid, so that the office manager can replace it. Please do not take plasters or bandages home, as each kit has to be complete at the start of every week.</p>' +
    '<p><b>Serious injuries</b> Call a first aider at once. Do not move the injured person unless they are in danger where they are. If you cannot find a first aider, ring reception on 200.</p>' +
    '<p><b>Emergencies</b> Call 999 first, and only then tell reception. They will send a colleague out to the street to meet the ambulance and will keep a lift free for the crew. There is a defibrillator, for use when somebody’s heart has stopped, on the wall behind the reception desk. You do not need any training to use it, because the machine tells you what to do at each step.</p>' +
    '<p><b>Reporting</b> Every accident, however small, must be recorded on the online form before the end of the next working day. Describe what happened and give the names of any witnesses. Please also report “near misses”, such as a loose cable that somebody almost fell over. The safety officer reads all the forms every month and looks for patterns.</p>' +
    '<p><b>Would you like to become a first aider?</b> The course takes three days and is held in work time. The certificate lasts for three years, and in each of those years you will receive one extra day of holiday to thank you for your help. Speak to the safety officer if you are interested.</p>',
  groups: [
    { type: 'gap', from: 15, to: 20, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS from the text for each answer.',
      html: '<ol class="pe-ol" start="15"><li>People who apply because of a health problem must send a letter from their [[15]].</li><li>The cost of the permit is taken each month from the employee’s [[16]].</li><li>Staff do not pay for their permit during a long absence if they [[17]] it.</li><li>Groups of three or more who come to work together can park in the [[18]] near the main entrance.</li><li>Staff who are using a different car for a short time should ask reception for a [[19]].</li><li>Staff will lose their permit if they receive three [[20]].</li></ol>' },
    { type: 'gap', from: 21, to: 27, instructions: 'Complete the notes below. Choose ONE WORD ONLY from the text for each answer.',
      html: '<h4>First aid and accidents</h4><table class="pe-form"><tr><td>First aiders</td><td>can be recognised by their green [[21]]</td></tr><tr><td>Minor injuries</td><td>use the kit, then fill in the sheet inside the [[22]]</td></tr><tr><td>Serious injuries</td><td>[[23]] the person only if it is not safe to stay there</td></tr><tr><td>Emergencies</td><td>call 999, then reception; somebody will wait for the ambulance in the [[24]]</td></tr><tr><td>Defibrillator</td><td>can be used by people who have had no [[25]]</td></tr><tr><td>Accident form</td><td>say what happened and who the [[26]] were</td></tr><tr><td>New first aiders</td><td>are given more [[27]] every year</td></tr></table>' }
  ]
},
{
  title: 'Section 3',
  heading: 'Going up: how the lift changed the city',
  text: '<p><b>A</b> People have been lifting heavy things with ropes and wheels since ancient times, and now and then somebody has thought of lifting people in the same way. In the 1740s, the king of France had a “flying chair” at his palace in Versailles, which was raised and lowered with ropes and weights. By the early nineteenth century, steam engines were driving platforms up and down in mines, factories and warehouses. Few people were keen to ride on them, however. Everything depended on a single rope, and ropes wore out. When one broke, there was nothing to stop the platform until it reached the ground.</p>' +
    '<p><b>B</b> The answer came from Elisha Otis, a mechanic in the state of New York, who was asked in the early 1850s to move some machinery to the upper floor of a factory. He designed a strong spring which was held flat by the pull of the rope. If the rope broke, the spring opened and its ends caught in metal teeth on either side of the shaft. Hardly anybody was interested, so in 1854 he took his invention to a great exhibition in New York City. There he stood on a platform high above the crowd and ordered an assistant to cut the rope. The platform dropped a few centimetres and stopped. Otis took off his hat and told the audience that he was quite safe.</p>' +
    '<p><b>C</b> Even before that, one man had been so sure that a safe passenger lift would come that he made space for it. When the businessman Peter Cooper planned a new college in New York in 1853, he told his builders to include an empty shaft running from the bottom to the top. He made it round, because he thought that would be the most sensible shape, and the college later had to have a lift specially made to fit. The first regular passenger lift began work in 1857, in a five-storey shop on Broadway which sold china and glass. It was driven by steam and moved more slowly than a person walking, but customers came just to try it.</p>' +
    '<p><b>D</b> The greatest effect of the lift was not on shopping but on the value of space. In the days of stairs, the best rooms in a building were one floor above the street, away from the noise but easy to reach. The higher you climbed, the lower the rent, and the rooms under the roof were left to servants and to people with little money. The lift turned this upside down. Now that nobody had to climb, the top floor offered light, quiet, cleaner air and a view. Hotels began to charge more for their highest rooms, and by the 1920s wealthy New Yorkers were competing for apartments on the roof.</p>' +
    '<p><b>E</b> For decades, passengers did not control the lift themselves. That was the job of an operator, usually in uniform, who opened the doors, worked a handle to set the speed and tried to stop level with the floor. Lifts that could run without an operator existed by about 1900, but the public did not like them, and many people who stepped into one stepped straight out again to look for the driver. Then, in September 1945, thousands of operators in New York stopped work in a dispute about pay and hours, and much of the city’s business stopped with them. Building owners, who had seen little reason to change, now became interested in automatic lifts. To calm nervous passengers, the makers added a telephone, a large red stop button and a recorded voice that spoke in a gentle tone.</p>' +
    '<p><b>F</b> As buildings grew taller, a new complaint was heard: the wait. According to a story that is often told in the business, the manager of one office block was given a choice between several expensive ways of making his lifts faster. Instead, he put up mirrors beside the doors on every floor, and the complaints stopped, because people were busy looking at themselves. True or not, mirrors are now common in such places. More recently, engineers have found a way to reduce the wait itself. In many new towers, passengers choose their floor on a screen in the lobby and are told which lift to take. People who are going to the same part of the building travel together, so each lift makes fewer stops.</p>' +
    '<p><b>G</b> The next limit is the rope. Steel is strong, but it is also heavy, and beyond about 500 metres a steel rope can hardly support anything more than its own weight. That is why people visiting the top of the very tallest buildings usually have to change lifts on the way. Lighter ropes made of carbon fibre are one solution, and lifts with no rope at all, moved by magnets, have been tested in a special tower in Germany. These could travel sideways as well as up and down, with several cars using the same shaft. If they are ever widely used, architects may have to think again about the shape of buildings, just as they did a century and a half ago.</p>',
  groups: [
    { type: 'headings', from: 28, to: 34, instructions: 'The text has seven paragraphs, A–G. Choose the correct heading for each paragraph from the list of headings below.',
      list: ['i  Making room for an invention that was still to come','ii  Passengers learn to manage without staff','iii  New rules after a serious accident','iv  An old idea with a dangerous weakness','v  Dealing with impatient passengers','vi  Why some people still prefer the stairs','vii  A public test of a safety device','viii  Looking for ways to go higher','ix  The best address moves to the top'],
      items: [{n:28,q:'Paragraph A'},{n:29,q:'Paragraph B'},{n:30,q:'Paragraph C'},{n:31,q:'Paragraph D'},{n:32,q:'Paragraph E'},{n:33,q:'Paragraph F'},{n:34,q:'Paragraph G'}] },
    { type: 'mcq', from: 35, to: 37, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:35, q:'What does the writer say about the lift in the shop on Broadway?', o:['It had been designed by Peter Cooper.','It was built inside a round shaft.','It attracted people although it was slow.','It was used mainly to carry china and glass.']},
      {n:36, q:'Before there were lifts, the rooms at the top of a building were usually', o:['cheaper than those lower down.','kept for the owner’s family.','used for storing things.','rented by people who wanted some quiet.']},
      {n:37, q:'What effect did the events of 1945 have?', o:['Lift operators in New York were given better pay.','Engineers invented a lift that needed no operator.','Passengers asked for the operators to come back.','Building owners became more willing to install automatic lifts.']}
    ]},
    { type: 'gap', from: 38, to: 40, instructions: 'Complete the summary below. Choose ONE WORD ONLY from the text for each answer.',
      html: '<h4>Problems in tall buildings</h4><p>In one well-known story, people stopped complaining about slow lifts after [[38]] had been placed near the doors. A more modern method is to ask passengers to select their floor in the [[39]], so that those who are going to the same area share a lift. In very tall buildings, a steel rope is a problem because of its [[40]], so engineers are testing other materials, as well as lifts that use no rope.</p>' }
  ]
}
],
answers: {1:'B',2:'F',3:'C',4:'D',5:'E',6:'A',7:'D',8:'FALSE',9:'TRUE',10:'FALSE',11:'NOT GIVEN',12:'TRUE',13:'NOT GIVEN',14:'TRUE',
15:['doctor'],16:['salary'],17:['suspend'],18:['priority spaces'],19:['temporary permit'],20:['warnings'],21:['badges'],22:['lid'],23:['move'],24:['street'],25:['training'],26:['witnesses'],27:['holiday'],
28:'iv',29:'vii',30:'i',31:'ix',32:'ii',33:'v',34:'viii',35:'C',36:'A',37:'D',38:['mirrors'],39:['lobby'],40:['weight']},
explain: {
  1: 'French Conversation: “the teacher will phone you for a short chat in French” before the booking is accepted.',
  2: 'German Refresher: without ten people by 1 September, “the course will not run”.',
  3: 'Introduction to Japanese: “expect about three hours of homework a week”. No other course gives a time for homework, and A and E say there is none.',
  4: 'Business English: the examination fee of £45 “is not included in the price”.',
  5: 'Italian Online: if you miss the live class, “a recording is available the next day”.',
  6: 'Spanish for Travellers: the group “meets at the town library, not in the main college building”.',
  7: 'Business English: “we can send the invoice straight to them”, which means to your employer.',
  8: 'You may go on using a paper pass “until the date printed on the front”. They stop being sold, but they still work.',
  9: 'You get the £3 back if you return the card “undamaged”.',
  10: 'It can be replaced for £5 “only if you registered the original card”, so this is not true for everybody.',
  11: 'The text says where to download the app, but it does not say whether it is free or costs money.',
  12: 'Passengers over 65 travel free “all day at weekends”. The 9.30 rule is only for Monday to Friday.',
  13: 'The text gives the discount now (30%), but it does not say what it was last year.',
  14: 'Drivers sell single tickets, but “they do not sell smart cards”.',
  15: 'People applying for health reasons need “a letter from your doctor”. The manager no longer has to sign.',
  16: 'The £5 a month is “taken directly from your salary”.',
  17: 'If you are away for more than four weeks, “you can suspend your permit” and you are not charged.',
  18: 'You plus at least two colleagues makes three people. They “may use the priority spaces beside the main entrance”.',
  19: 'If you use another car for a few days, “reception can give you a temporary permit”.',
  20: '“After three warnings”, a member of staff loses their permit for the rest of the year.',
  21: 'First aiders “wear green badges so that visitors can find them quickly”.',
  22: 'You write what you have taken “on the sheet inside the lid” of the kit.',
  23: '“Do not move the injured person unless they are in danger where they are.”',
  24: 'Reception will send a colleague “out to the street to meet the ambulance”.',
  25: '“You do not need any training to use it”, because the machine tells you what to do.',
  26: 'You must describe what happened and “give the names of any witnesses”.',
  27: 'First aiders get “one extra day of holiday” in each of the three years.',
  28: 'Paragraph A says people have lifted things “since ancient times”, but “everything depended on a single rope, and ropes wore out”.',
  29: 'In paragraph B, Otis showed his safety spring to a crowd by having the rope cut while he stood on the platform.',
  30: 'In paragraph C, Cooper included “an empty shaft” in his building before a safe passenger lift existed.',
  31: 'Paragraph D explains that the top floor used to be cheap, but the lift “turned this upside down”.',
  32: 'Paragraph E describes the change from lifts with an operator to automatic lifts, and how nervous passengers were calmed.',
  33: 'Paragraph F is about “a new complaint”, the wait, and two ways of dealing with it.',
  34: 'Paragraph G explains the limit of steel ropes and the new ideas that could help lifts go beyond it.',
  35: 'It “moved more slowly than a person walking, but customers came just to try it”. The round shaft was in Cooper’s college.',
  36: '“The higher you climbed, the lower the rent.” Quiet was a reason to like the top floor only after lifts arrived.',
  37: 'After operators stopped work, building owners “became interested in automatic lifts”. These had already existed since about 1900, so B is wrong.',
  38: 'The manager “put up mirrors beside the doors on every floor, and the complaints stopped”.',
  39: 'Passengers “choose their floor on a screen in the lobby”.',
  40: 'Beyond about 500 metres, a steel rope can hardly support “anything more than its own weight”.'
}
},

/* ============================ WRITING ============================ */
writing: {
  academic: {
    t1: { prompt: 'The table below shows the percentage of adults in one country who visited five types of attraction at least once in 2004, 2014 and 2024.<br><br>Summarise the information by selecting and reporting the main features, and make comparisons where relevant.<br><br>Write at least 150 words.',
      chart: { type: 'table', title: 'Adults who visited each type of attraction at least once in the year (%)', cols: ['Type of attraction','2004','2014','2024'], rows: [['Cinemas',62,66,47],['Historic buildings',35,41,49],['Museums and galleries',31,38,44],['Theatres',28,27,21],['Zoos and wildlife parks',24,29,30]] } },
    t2: { prompt: 'In many cities, old buildings are being knocked down so that modern ones can be built in their place. Some people think that old buildings should be protected. Others believe that the land should be used for new homes and offices.<br><br>Discuss both these views and give your own opinion.<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  },
  gt: {
    t1: { prompt: 'You are renting a flat, and there is a problem with something in the kitchen.<br><br>Write a letter to your landlord. In your letter<ul><li>describe the problem</li><li>explain how it is affecting you</li><li>say what you would like the landlord to do</li></ul>Write at least 150 words. You do NOT need to write any addresses.<br><br>Begin your letter as follows: <i>Dear ...,</i>' },
    t2: { prompt: 'Children today spend much more of their free time looking at screens than children did in the past.<br><br>What are the reasons for this? What can parents and schools do to encourage other activities?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  }
},

/* ============================ SPEAKING ============================ */
speaking: {
  part1: [
    'Let’s talk about your work or studies. Do you work, or are you a student?',
    'What do you enjoy most about it?',
    'Is there anything about it that you would like to change?',
    'Now let’s talk about music. What kind of music do you like?',
    'Did you learn to play an instrument when you were a child?',
    'Do you prefer listening to music alone or with other people?',
    'Now let’s talk about weekends. What do you usually do at the weekend?',
    'Do you ever have to work or study at the weekend?',
    'How would you like to spend next weekend?'
  ],
  topic: 'travel and tourism',
  part2: { card: 'Describe a place you have visited that you would like to go back to.', points: ['where it is','when you went there','what you did there'], last: 'and explain why you would like to go back.', follow: 'Do you think you will go back there soon?' },
  part3: [
    'Why do some people enjoy going back to the same place for their holidays?',
    'How has tourism changed in your country in recent years?',
    'Who should pay to look after popular tourist places, visitors or local people?',
    'To what extent does tourism help people to understand other cultures?',
    'Do you think that people will travel less for pleasure in the future?'
  ]
}
};
