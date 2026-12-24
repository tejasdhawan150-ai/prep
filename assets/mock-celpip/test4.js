/* PrepEve CELPIP-General Practice Test 4.
   Original content written by PrepEve in the format of the computer-delivered CELPIP-General test.
   It is not official CELPIP material and is not connected to Paragon Testing Enterprises.
   Listening scripts are kept as data (speaker key + text) so that recorded audio can be added later:
   put files named after each section's "clip" (e.g. l1s1.mp3) in the folder set in "audio" and they play instead of browser speech. */
window.PE_TEST = {
id: 'celpip-4',
title: 'PrepEve CELPIP Practice Test 4',
audio: '',            /* e.g. '/assets/mock-celpip/audio/t4/' once recordings exist */
scene: '<img src="/assets/mock-celpip/scenes/4.webp" alt="A busy scene with many people doing different things" width="1200" height="675">',
sceneText: '',

/* ============================ LISTENING ============================ */
/* Real CELPIP-General Listening has 6 parts and 38 questions. This test has Parts 1 to 4 (24 questions). */
listening: {
narrator: { name: 'Narrator', g: 'M' },
parts: [
{
  id: 'L1', title: 'Part 1: Listening to Problem Solving',
  intro: 'Listening Part 1: Listening to Problem Solving. In this part, you will hear a conversation in three sections. You will hear each section only once. After each section, you will answer two or three questions.',
  context: 'Marcus and Leila work in the same office. They have ordered lunch for forty people who are visiting their company today.',
  speakers: { M: { name: 'Marcus', g: 'M' }, L: { name: 'Leila', g: 'F' } },
  sections: [
  { clip: 'l1s1', script: [
    ['M', 'Leila, is the food here yet? The visitors from Montreal come out of their meeting at twelve-thirty.'],
    ['L', 'No, and that’s strange, because it was supposed to come at eleven. I’ve just called the restaurant. Their driver says he dropped it off at ten to eleven, and that someone signed for it.'],
    ['M', 'Signed for it? Who?'],
    ['L', 'Someone called Pat.'],
    ['M', 'We don’t have a Pat here. Hang on. What address did you give them?'],
    ['L', 'I didn’t give them one. I just opened our account on their website and pressed the button to order again.'],
    ['M', 'But the last time we ordered was in the spring, before we moved! The account must still have our old address, on Weller Street.'],
    ['L', 'Oh no. So there are forty hot lunches sitting on the other side of town, with people we’ve never met. I’m so sorry, Marcus.'],
    ['M', 'Don’t be. I was the one who had to change our address everywhere when we moved. I made a long list, and I clearly forgot to put the restaurant on it.'],
    ['L', 'Well, it’s eleven-thirty. We have one hour to find lunch for forty people.']
  ], answerSecs: 90, qs: [
    { n: 1, q: 'What did the restaurant tell Leila?', o: ['The food had already been delivered.', 'The driver was going to be late.', 'Nobody was there to sign for the food.', 'The order had never been received.'], a: 'A', skill: 'detail', why: 'The driver says that “he dropped it off at ten to eleven” and that a person called Pat signed for it.' },
    { n: 2, q: 'Why did the food go to the wrong place?', o: ['Leila typed the address incorrectly.', 'The driver could not find the office.', 'An old address was still in the account.', 'Pat ordered lunch from the same restaurant.'], a: 'C', skill: 'infer', why: 'Leila did not give an address. The company has moved, and the account “must still have our old address.”' },
    { n: 3, q: 'How does Marcus feel about the mistake?', o: ['He is annoyed with Leila.', 'He thinks it is his own fault.', 'He blames the restaurant.', 'He thinks it does not matter.'], a: 'B', skill: 'attitude', why: 'Marcus tells Leila not to be sorry. It was his job to change the address everywhere, and he “clearly forgot” the restaurant.' }
  ] },
  { clip: 'l1s2', script: [
    ['L', 'I’ve just talked to Pat, who works at the company in our old office. They have all our boxes in their front hall. Nobody has opened them.'],
    ['M', 'Great, then let’s go and get them! It’s only twenty minutes by car.'],
    ['L', 'Usually, yes. But the bridge is down to one lane this week. The driver told me it took him forty-five minutes to get across.'],
    ['M', 'So an hour and a half, there and back. That’s no good. Could the restaurant cook everything again?'],
    ['L', 'I asked. They need at least three hours for a group this size.'],
    ['M', 'OK, what about the bakery downstairs? They make sandwiches, and they always have a few without meat.'],
    ['L', 'Good idea. I’ll run down and ask if they can make forty. But wait. One of the visitors, Mr. Tremblay, can’t eat nuts. The bakery puts nuts in almost everything.'],
    ['M', 'Then I’ll buy him a salad from the grocery store next door. I can get fruit and cold drinks for everyone at the same time.'],
    ['L', 'Perfect. I’ll meet you back here in ten minutes.']
  ], answerSecs: 90, qs: [
    { n: 4, q: 'What does Leila find out from Pat?', o: ['The food has been sent back.', 'The boxes have been opened.', 'The food was eaten this morning.', 'The boxes are at the old office.'], a: 'D', skill: 'detail', why: 'Pat’s company is in the old office, and it has “all our boxes” in the front hall. Nobody has opened them.' },
    { n: 5, q: 'Why don’t Marcus and Leila go and get the food?', o: ['They would come back too late.', 'They do not have a car.', 'The bridge is closed all week.', 'Pat needs to leave soon.'], a: 'A', skill: 'infer', why: 'With the slow bridge, the trip would take “an hour and a half,” but the visitors will be ready for lunch in one hour.' },
    { n: 6, q: 'Why is Marcus going to buy a salad for Mr. Tremblay?', o: ['He does not eat meat.', 'He has to leave early.', 'He does not like sandwiches.', 'He cannot eat nuts.'], a: 'D', skill: 'detail', why: 'Leila says that Mr. Tremblay “can’t eat nuts,” and the bakery puts nuts in almost everything.' }
  ] },
  { clip: 'l1s3', script: [
    ['L', 'Good news! The bakery will have forty sandwiches ready at twenty after twelve.'],
    ['M', 'Fantastic. The salad’s in the fridge, and the drinks are on the table. But what about all that food at our old office? It’s such a shame to throw it out.'],
    ['L', 'It won’t be thrown out. I told Pat to share it with everyone on their floor.'],
    ['M', 'Oh, good. At least somebody will have a hot lunch today!'],
    ['L', 'And I’ve written a short note for our visitors, because the program says that they’re getting curry.'],
    ['M', 'Good thinking. Should we go down and wait for the sandwiches?'],
    ['L', 'You go ahead. I’ll clear the big table.'],
    ['M', 'Actually, give me two minutes at my computer first. I don’t want our next lunch to end up on Weller Street, too.']
  ], answerSecs: 60, qs: [
    { n: 7, q: 'What will happen to the food at the old office?', o: ['It will be thrown out.', 'Other people will eat it.', 'The restaurant will pick it up.', 'Marcus will get it after work.'], a: 'B', skill: 'detail', why: 'Leila told Pat “to share it with everyone on their floor,” so it will not be thrown out.' },
    { n: 8, q: 'What will Marcus probably do next?', o: ['bring up the sandwiches', 'write a note to the visitors', 'correct the company’s address', 'clear the big table'], a: 'C', skill: 'infer', why: 'Marcus needs two minutes at his computer because he does not want the next lunch “to end up on Weller Street,” which is the old address.' }
  ] }
  ]
},
{
  id: 'L2', title: 'Part 2: Listening to a Daily Life Conversation',
  intro: 'Listening Part 2: Listening to a Daily Life Conversation. You will hear a conversation. You will hear it only once. Then you will answer five questions.',
  context: 'Nina is at a hardware store. She is talking to Curtis at the rental counter.',
  speakers: { C: { name: 'Curtis', g: 'M' }, N: { name: 'Nina', g: 'F' } },
  sections: [
  { clip: 'l2', script: [
    ['C', 'Good afternoon. What can I do for you?'],
    ['N', 'Hi. I need to rent a carpet cleaner. We’re moving out on Sunday, and we won’t get our deposit back if the carpets are dirty.'],
    ['C', 'No problem. How big is the place?'],
    ['N', 'Two bedrooms and a hallway. My son spilled grape juice in one of them.'],
    ['C', 'Ah, that happens. Well, we have two machines. Is there an elevator in your building?'],
    ['N', 'No, and we’re on the third floor.'],
    ['C', 'Then you want the small one. The big one is a bit faster, but it weighs forty kilos. They clean equally well, and they’re the same price.'],
    ['N', 'The small one, then. How much is it?'],
    ['C', 'Twenty dollars for four hours, or thirty-two for a full day. But here’s a tip. If you pick it up after five, you only pay for four hours, and you can keep it until ten the next morning.'],
    ['N', 'Oh, nice! I’ll come tomorrow after work, then.'],
    ['C', 'You’ll need soap, too. One bottle should be enough. I’d take two, though, and you can bring the second one back if you don’t open it.'],
    ['N', 'OK. And what do I do about the grape juice?'],
    ['C', 'Use this spray, but test it first in a corner that nobody will see, like inside a closet. It can take the colour out of some carpets.'],
    ['N', 'Good to know. Do I have to clean the machine before I bring it back?'],
    ['C', 'Just empty the dirty water out of the tank. If we have to do it for you, there’s a ten-dollar charge.'],
    ['N', 'I’ll remember that. See you tomorrow!']
  ], answerSecs: 150, qs: [
    { n: 9, q: 'Why does Nina need to clean her carpets?', o: ['She has visitors coming on Sunday.', 'She wants to sell the carpets.', 'Her neighbours have complained.', 'She is leaving her apartment.'], a: 'D', skill: 'detail', why: 'Nina says, “We’re moving out on Sunday,” and they will only get their deposit back if the carpets are clean.' },
    { n: 10, q: 'Why does Curtis recommend the small machine?', o: ['It works faster.', 'It costs less to rent.', 'It is easier to carry upstairs.', 'It cleans better.'], a: 'C', skill: 'infer', why: 'Nina lives on the third floor with no elevator, and the big machine “weighs forty kilos.” Both machines clean equally well and cost the same.' },
    { n: 11, q: 'What is the advantage of picking up the machine after five?', o: ['Nina can keep it overnight.', 'Nina will get the soap for free.', 'The big machine will be available.', 'The store will be less busy.'], a: 'A', skill: 'detail', why: 'Nina will pay for only four hours and “can keep it until ten the next morning.”' },
    { n: 12, q: 'What should Nina do before she uses the spray on the juice?', o: ['mix it with the soap', 'try it in a hidden place', 'open all the windows', 'wash the carpet with water'], a: 'B', skill: 'detail', why: 'Curtis tells her to “test it first in a corner that nobody will see,” because it can take the colour out.' },
    { n: 13, q: 'When would Nina have to pay ten dollars more?', o: ['if she opens the second bottle', 'if she brings the machine back at ten', 'if she uses the machine in the hallway', 'if she leaves dirty water in the tank'], a: 'D', skill: 'detail', why: 'Nina has to empty the tank. Curtis says, “If we have to do it for you, there’s a ten-dollar charge.”' }
  ] }
  ]
},
{
  id: 'L3', title: 'Part 3: Listening for Information',
  intro: 'Listening Part 3: Listening for Information. You will hear a conversation. You will hear it only once. Then you will answer six questions.',
  context: 'Samir has just bought a condo in a large building. He is talking to Joyce, the building manager.',
  speakers: { S: { name: 'Samir', g: 'M' }, J: { name: 'Joyce', g: 'F' } },
  sections: [
  { clip: 'l3', script: [
    ['J', 'Come in, Samir, and congratulations on your new home! You’re in number six-oh-two, right?'],
    ['S', 'Right. I get my keys at the end of the month, and I wanted to ask you about moving in.'],
    ['J', 'I’m glad you did. We have a few rules, and some people only find out about them when the truck is already at the door. First, you have to reserve the big elevator. It’s free, but we only allow one move a day, so please do it at least two weeks ahead.'],
    ['S', 'Could I move in on a Sunday? My brother is free that day.'],
    ['J', 'I’m sorry, no moves on Sundays. Any other day is fine, from nine until four. I’ll also need a cheque from you for two hundred and fifty dollars. When you’ve finished moving, you and I will look at the walls and the elevator together. If nothing is damaged, I’ll hand you back your cheque right then.'],
    ['S', 'That sounds reasonable. What about parking? Is there space for visitors?'],
    ['J', 'There are five spots beside the front door. They’re free during the day, but anyone who stays overnight has to put a pass in the window. You’ll get two passes with your keys. Your own spot is underground, number eighty-one.'],
    ['S', 'Great. Now, I’d also like to change the kitchen floor before I bring in my furniture. I want to put in tile.'],
    ['J', 'Ah. You can paint, or put in new cupboards, without asking anyone. But for a new floor, you need a yes from the condo board, because it can be noisy for the people below you. You fill in a form, and they look at it at their monthly meeting. The last one was yesterday, I’m afraid.'],
    ['S', 'Oh well. The old floor isn’t that bad.'],
    ['J', 'I’ll give you the form today. Now, garbage. There’s a small room for that on every floor, and the recycling bins are in the basement. But please don’t leave big things there, like a mattress or a sofa. Call the city, and they’ll come and take them away.'],
    ['S', 'OK. And is there anything fun in the building?'],
    ['J', 'There is! We have a gym on the ground floor, and a party room that you can rent. But what I like best is our dinner on the roof, on the last Friday of every month. Everyone brings something to eat. That’s how I got to know most of the people here.'],
    ['S', 'I make a very good lentil soup.'],
    ['J', 'Then you’ll be very popular!']
  ], answerSecs: 180, qs: [
    { n: 14, q: 'What does Samir have to do before he moves in?', o: ['pay for the elevator', 'reserve the elevator', 'choose a Sunday', 'meet the condo board'], a: 'B', skill: 'detail', why: 'Joyce says, “you have to reserve the big elevator,” at least two weeks ahead. It is free, and Sundays are not allowed.' },
    { n: 15, q: 'When will Samir get his cheque back?', o: ['on the day of his move', 'two weeks after his move', 'at the end of the month', 'after the next board meeting'], a: 'A', skill: 'detail', why: 'When the move is finished, Joyce will check for damage with him and return the cheque “right then.”' },
    { n: 16, q: 'What does Joyce say about parking for visitors?', o: ['Visitors have to park underground.', 'Visitors have to pay during the day.', 'Visitors need a pass if they stay overnight.', 'Visitors can use Samir’s spot only.'], a: 'C', skill: 'detail', why: 'Anyone “who stays overnight has to put a pass in the window.” The five spots by the front door are free during the day.' },
    { n: 17, q: 'What can we understand about Samir’s new kitchen floor?', o: ['The board has already said no to it.', 'The people below have complained about it.', 'It will cost more than he expected.', 'It will not be ready when he moves in.'], a: 'D', skill: 'infer', why: 'Samir needs a yes from the board, but the monthly meeting “was yesterday.” The next one is about a month away, and Samir says that the old floor “isn’t that bad.”' },
    { n: 18, q: 'What should Samir do if he wants to get rid of a sofa?', o: ['put it in the garbage room', 'call the city', 'take it to the basement', 'ask Joyce to move it'], a: 'B', skill: 'detail', why: 'Joyce says not to leave big things in the building. “Call the city, and they’ll come and take them away.”' },
    { n: 19, q: 'How did Joyce meet many of the people in the building?', o: ['by using the gym', 'by renting the party room', 'by going to the monthly dinners', 'by helping them to move in'], a: 'C', skill: 'detail', why: 'Joyce talks about the dinner on the roof on the last Friday of the month and says, “That’s how I got to know most of the people here.”' }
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
    ['N', 'In local news, families in the east end of Harwick have found a new way to get their children to school. They call it a walking school bus, and it has no wheels, no engine and no driver.'],
    ['N', 'Every morning, two parents in bright yellow vests set out from the corner of Elm Street and Fourth Avenue. They follow the same route each day, with six stops along the way, and at every stop more children join the line. By the time they reach Parkview Elementary School, there are usually about twenty-five children walking behind them.'],
    ['N', 'The idea came from the school’s principal, Yasmin Rahal, who was worried about the number of cars outside the front doors. “We had people stopping on the crosswalk and turning around in the driveway, all in the same ten minutes,” Rahal said. “Most of them live close enough to walk. But they told me they couldn’t walk here and back and still get to work on time. Now each parent only has to do it once every two weeks.”'],
    ['N', 'The town paid for the yellow vests, and a local shoe store has given the group forty umbrellas for rainy days.'],
    ['N', 'Since the project began in September, there are only about half as many cars at the school. Teachers have noticed another change. They say that children who walk are wide awake when they arrive, and that lessons can start right away.'],
    ['N', 'The group walks in rain and snow, but not when it is colder than minus twenty-five. On those days, parents get a text message by seven in the morning, and they have to take their children to school themselves.'],
    ['N', 'Two other schools hope to start their own walking bus in the spring. Anyone who would like to help can come to an information evening at the public library on January twentieth.']
  ], answerSecs: 150, qs: [
    { n: 20, q: 'What is the news item mainly about?', o: ['a group that takes children to school on foot', 'a plan to buy new buses for a school', 'a course that teaches children about traffic', 'a new road beside an elementary school'], a: 'A', skill: 'gist', why: 'The report is about a “walking school bus,” in which parents walk to school with a group of children. There is no real bus.' },
    { n: 21, q: 'Why was Yasmin Rahal worried?', o: ['Many children were often late.', 'Some children were walking alone.', 'The school bus cost too much.', 'There were too many cars at the school.'], a: 'D', skill: 'detail', why: 'Rahal was worried about “the number of cars outside the front doors.”' },
    { n: 22, q: 'According to Rahal, why didn’t parents walk with their children before?', o: ['They lived too far away.', 'They did not have enough time.', 'They thought the route was dangerous.', 'They did not know the other families.'], a: 'B', skill: 'detail', why: 'Parents said they “couldn’t walk here and back and still get to work on time.” Most of them live close enough to walk.' },
    { n: 23, q: 'What change have teachers noticed?', o: ['Fewer children are sick.', 'Children are tired after the walk.', 'Children are ready to learn sooner.', 'More children bring umbrellas.'], a: 'C', skill: 'detail', why: 'Teachers say children who walk are “wide awake when they arrive” and that lessons can start right away.' },
    { n: 24, q: 'What happens on extremely cold days?', o: ['Parents bring their own children.', 'The walk starts later than usual.', 'The school is closed.', 'The children take a real bus.'], a: 'A', skill: 'detail', why: 'When it is colder than minus twenty-five, parents get a text message and “have to take their children to school themselves.”' }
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
  text: '<div class="pm-mail"><p class="pm-mail-h"><b>From:</b> Renata Costa<br><b>To:</b> Felix Costa<br><b>Subject:</b> A very big favour</p>' +
    '<p>Hi Felix,</p>' +
    '<p>Thank you for the pictures from Grandma’s birthday! The one of her laughing at the cake is on my desk at work now, and everybody who walks by asks me who took it. That gave me an idea, and I think you should sit down before you read the next sentence. Would you take the pictures at our wedding?</p>' +
    '<p>As you know, it’s on Saturday, September 12, at Uncle Jorge’s farm. We had already hired a photographer, but she called last week to say that she’s moving to Vancouver in August. The truth is that I was almost relieved. In her pictures, everyone stands very straight and looks at the camera. In yours, people look like themselves.</p>' +
    '<p>I don’t want you to work all day, because you’re my cousin first. We would only need you for an hour before the ceremony, for the ceremony itself, and for the group pictures right after it. By five o’clock, I want to see you put the camera down and pick up a plate! Our friend Noor will take a few pictures of the dancing on her phone.</p>' +
    '<p>I know that your own camera is getting old. Luis’s sister has an excellent one, and she’s happy to lend it to you for the summer, so you’d have time to practise with it. It would also be a good idea to come and see the farm before the big day. We’d like to have the group pictures under the apple trees, but they’re so thick with leaves in September that nobody may be able to see our faces.</p>' +
    '<p>If this sounds like too much pressure, just say no. Nobody will be upset, and you’ll still get cake! Could you tell me by the end of June?</p>' +
    '<p>Love,<br>Renata</p></div>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the message.', items: [
    { n: 1, q: 'Why is Renata writing to Felix?', o: ['to ask him to photograph her wedding', 'to invite him to a birthday party', 'to ask him to find a photographer', 'to tell him that the wedding has been moved'], a: 'A', skill: 'gist', why: 'Renata asks, “Would you take the pictures at our wedding?” The rest of the message gives the details.' },
    { n: 2, q: 'Why does Renata tell Felix to sit down?', o: ['Her message is very long.', 'She has some bad news.', 'She thinks he works too hard.', 'Her question may surprise him.'], a: 'D', skill: 'infer', why: 'Renata tells Felix to sit down “before you read the next sentence,” which is her big question. People say this before something surprising.' },
    { n: 3, q: 'What does Renata like about Felix’s pictures?', o: ['The light in them is always good.', 'Everyone is looking at the camera.', 'The people in them look natural.', 'They were all taken at family parties.'], a: 'C', skill: 'infer', why: 'Renata writes, “In yours, people look like themselves.” It is the other photographer’s pictures where everyone looks at the camera.' },
    { n: 4, q: 'What does Renata say about the work on the wedding day?', o: ['It will start with the group pictures.', 'It will be finished by five o’clock.', 'It will include the dancing.', 'It will take the whole day.'], a: 'B', skill: 'detail', why: 'Renata wants Felix to put the camera down “by five o’clock.” Noor will take the pictures of the dancing.' },
    { n: 5, q: 'Who is offering to lend Felix a camera?', o: ['Luis’s sister', 'Uncle Jorge', 'Noor', 'the first photographer'], a: 'A', skill: 'detail', why: 'Renata writes that Luis’s sister has an excellent camera and is “happy to lend it to you for the summer.”' },
    { n: 6, q: 'What problem could there be with the apple trees?', o: ['They may have no leaves in September.', 'They may be too far from the ceremony.', 'They may make the pictures too dark.', 'They may be too small for the whole group.'], a: 'C', skill: 'infer', why: 'The trees are “so thick with leaves in September that nobody may be able to see our faces,” so there may not be enough light.' }
  ] },
  { type: 'cloze', ins: 'Here is a response to the message. Complete the response by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Dear Renata,</p><p>I did sit down, and I’m glad that I did! I’ve never taken pictures at a wedding before, so I’m a little [[7]], but my answer is yes. Please thank Luis’s sister for offering me her [[8]]. I’ll pick it up at the end of July, which gives me about [[9]] to get used to it before the wedding.</p><p>You’re right that I should [[10]] first. Could we do it one Saturday in August? I’d like to be there at the same time of day as the ceremony, to see where the sun is.</p><p>It’s very kind of you to give me the evening off. But I’ve seen Uncle Jorge dance, so I can’t promise that I’ll really [[11]]!</p><p>Love,<br>Felix</p></div>',
    items: [
    { n: 7, o: ['disappointed', 'bored', 'angry', 'nervous'], a: 'D', skill: 'cloze', why: 'Felix has never done this before, and “but my answer is yes” shows that he feels nervous but still wants to do it.' },
    { n: 8, o: ['phone', 'camera', 'farm', 'car'], a: 'B', skill: 'cloze', why: 'Renata wrote that Luis’s sister is happy to lend Felix her excellent camera. The farm belongs to Uncle Jorge.' },
    { n: 9, o: ['one week', 'three months', 'six weeks', 'half a year'], a: 'C', skill: 'cloze', why: 'The wedding is on September 12. From the end of July, that is about six weeks.' },
    { n: 10, o: ['visit the farm', 'talk to Noor', 'hire a professional', 'take a class'], a: 'A', skill: 'cloze', why: 'Renata suggested that Felix “come and see the farm before the big day,” and Felix wants to see where the sun is.' },
    { n: 11, o: ['come to the ceremony', 'eat any of the cake', 'take the group pictures', 'put the camera down at five'], a: 'D', skill: 'cloze', why: 'Renata told Felix to stop at five. Felix would like to take pictures of Uncle Jorge dancing, so he may not stop then.' }
  ] }
  ]
},
{
  id: 'R2', title: 'Part 2: Reading to Apply a Diagram', mins: 9,
  heading: 'Read the following information from a cellphone company.',
  text: '<div class="pm-diag"><p class="pm-diag-t">Pinewave Mobile &middot; Monthly Phone Plans</p><div class="pm-diag-g">' +
    '<div class="pm-dc"><b>Basic</b><dl><dt>Price per month</dt><dd>$25</dd><dt>Data</dt><dd>2 GB</dd><dt>Calls and texts</dt><dd>Canada</dd></dl><p>20% off for students and for people aged 65 or over.</p></div>' +
    '<div class="pm-dc"><b>Everyday</b><dl><dt>Price per month</dt><dd>$40</dd><dt>Data</dt><dd>15 GB</dd><dt>Calls and texts</dt><dd>Canada</dd></dl><p>20% off for students and for people aged 65 or over.</p></div>' +
    '<div class="pm-dc"><b>Traveller</b><dl><dt>Price per month</dt><dd>$60</dd><dt>Data</dt><dd>30 GB</dd><dt>Calls and texts</dt><dd>Canada, U.S., Mexico</dd></dl><p>No discounts.</p></div>' +
    '<div class="pm-dc"><b>Family Share</b><dl><dt>Price per month</dt><dd>$110 for up to 4 phones</dd><dt>Data</dt><dd>60 GB to share</dd><dt>Calls and texts</dt><dd>Canada, U.S.</dd></dl><p>One bill for everyone. No discounts.</p></div>' +
    '</div><p class="pm-note" style="margin:8px 0 0">One-time starting fee: $15 for each phone. Keep your old number for free.</p></div>',
  groups: [
  { type: 'cloze', ins: 'Read the following email about the phone plans. Complete the email by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Hi Asha,</p><p>I’ve been comparing the plans at Pinewave Mobile, because I think you, Mom and I are all paying too much for our phones.</p><p>Let’s start with Mom. She makes a lot of calls, but she hardly uses any data, so the [[12]] would be enough for her. She turned 68 in May, so she would only pay [[13]] a month. You and I are more expensive! You’re in Buffalo for work every week, so you need calls in the [[14]]. I don’t travel much, but I use about 20 GB of data a month, because I watch hockey on the train. The cheapest single plan with enough data for me is the Traveller plan, and it would be the right one for you, too. Together, the three of us would pay [[15]] a month.</p><p>Then I looked at the Family Share plan. It has everything that we need, and we would save another [[16]]!</p><p>Mom isn’t sure about it. She has had the same phone number for nineteen years, and she thinks that a new company will give her a new one. I’ll show her the information when I see her on Sunday.</p><p>Before we decide, could you find out when your contract with your old company ends? I don’t want you to pay extra for leaving early.</p><p>Nikhil</p></div>',
    items: [
    { n: 12, o: ['Basic plan', 'Everyday plan', 'Traveller plan', 'Family Share plan'], a: 'A', skill: 'diagram', why: 'Their mother “hardly uses any data,” so the cheapest plan, with 2 GB and calls in Canada, is enough.' },
    { n: 13, o: ['$5', '$20', '$25', '$32'], a: 'B', skill: 'diagram', why: 'People aged 65 or over get 20% off. $25 − $5 = $20.' },
    { n: 14, o: ['evening', 'north of Canada', 'whole of Mexico', 'United States'], a: 'D', skill: 'diagram', why: 'Asha is in Buffalo every week, which is in the United States. Only the Traveller and Family Share plans include calls there.' },
    { n: 15, o: ['$120', '$145', '$140', '$110'], a: 'C', skill: 'diagram', why: '$20 for their mother + $60 for Asha + $60 for Nikhil = $140.' },
    { n: 16, o: ['$20 a month', '$30 a month', '$35 a month', '$50 a month'], a: 'B', skill: 'diagram', why: 'The Family Share plan is $110 a month and three single plans are $140, so they would save $30.' }
  ] },
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given.', items: [
    { n: 17, q: 'How much will the family pay in starting fees?', o: ['$15', '$30', '$60', '$45'], a: 'D', skill: 'diagram', why: 'The starting fee is $15 for each phone, and there are three phones: $15 × 3 = $45.' },
    { n: 18, q: 'What does Nikhil ask Asha to do?', o: ['check the date when her contract ends', 'talk to their mother on Sunday', 'use less data every month', 'call the new phone company'], a: 'A', skill: 'detail', why: 'He writes, “could you find out when your contract with your old company ends?” He will talk to their mother himself.' },
    { n: 19, q: 'What will Nikhil probably tell his mother on Sunday?', o: ['She will need a new phone.', 'Her calls will cost less.', 'She can keep her phone number.', 'She will get her own bill.'], a: 'C', skill: 'infer', why: 'She is afraid of losing her number, but the information says, “Keep your old number for free.”' }
  ] }
  ]
},
{
  id: 'R3', title: 'Part 3: Reading for Information', mins: 10,
  heading: 'Read the following article.',
  text: '<h4>The voice of the lake</h4>' +
    '<p><b>A.</b> For many Canadians, there is no better sign of summer than the call of the common loon. With its black head, red eyes and neat white spots, the bird is easy to recognize, and since 1987 it has also been swimming across the one-dollar coin, which people soon began to call the “loonie.” Loons spend the summer on quiet lakes in almost every part of the country. A pair will often return to the same lake year after year, and many cottage owners think of “their” loons as neighbours.</p>' +
    '<p><b>B.</b> The loon is built for diving. Most birds have light, hollow bones, but many of a loon’s bones are solid, which helps it to sink quickly below the surface. Its strong legs are set far back on its body, like the engine on a boat. This makes it an excellent swimmer, but on land it can hardly walk, so it leaves the water only to nest. Getting into the air is not easy, either. A loon is heavy and its wings are quite small, so it has to run a long way across the water before it can take off. That is why you will rarely see one on a small pond.</p>' +
    '<p><b>C.</b> Loons make several different sounds, and each one has its own purpose. The long, sad call that campers hear at night helps two birds to find each other in the dark. A second call sounds like wild laughter, but it is not a happy sound. It means that the bird is upset, perhaps because a canoe or an eagle has come too close. A third call is made only by males, to tell other males to stay away. No two males sound exactly the same, so researchers can tell which bird is calling without even seeing it.</p>' +
    '<p><b>D.</b> Loons usually lay two eggs, in a nest at the very edge of the water. The young birds can swim almost at once, but during their first weeks they often ride on a parent’s back, where they are warm and safe from large fish. A nest beside the water has one serious disadvantage: the waves from a fast boat can wash the eggs away. Boat drivers are therefore asked to slow down near the shore in early summer. Every year, hundreds of volunteers also watch the loons on their own lakes and report how many young birds they see.</p>',
  groups: [
  { type: 'para', ins: 'Decide which paragraph, A to D, has the information given in each statement below. Select E if the information is not given in any of the paragraphs.', items: [
    { n: 20, q: 'Moving around on land is difficult for loons.', a: 'B', skill: 'locate', why: 'Paragraph B: a loon’s legs are far back on its body, and “on land it can hardly walk.”' },
    { n: 21, q: 'One of the loon’s calls shows that it feels threatened.', a: 'C', skill: 'locate', why: 'Paragraph C: the call that sounds like laughter “means that the bird is upset,” perhaps because something has come too close.' },
    { n: 22, q: 'Loons often come back to a place where they have lived before.', a: 'A', skill: 'locate', why: 'Paragraph A: a pair “will often return to the same lake year after year.”' },
    { n: 23, q: 'Boats that go too fast can destroy a loon’s eggs.', a: 'D', skill: 'locate', why: 'Paragraph D: “the waves from a fast boat can wash the eggs away.”' },
    { n: 24, q: 'Loons need a lot of space when they start to fly.', a: 'B', skill: 'locate', why: 'Paragraph B: a loon “has to run a long way across the water before it can take off.”' },
    { n: 25, q: 'Most loons spend the winter near the ocean.', a: 'E', skill: 'notgiven', why: 'No paragraph says where loons go in winter. Paragraph A only talks about where they spend the summer, so the answer is E.' },
    { n: 26, q: 'Experts can recognize a single bird by the sound that it makes.', a: 'C', skill: 'locate', why: 'Paragraph C: no two males sound the same, so “researchers can tell which bird is calling.”' },
    { n: 27, q: 'Members of the public help to collect information about loons.', a: 'D', skill: 'locate', why: 'Paragraph D: “hundreds of volunteers” watch the loons and report how many young birds they see.' },
    { n: 28, q: 'There is a picture of a loon on some Canadian money.', a: 'A', skill: 'locate', why: 'Paragraph A: since 1987, the loon has been “swimming across the one-dollar coin.”' }
  ] }
  ]
},
{
  id: 'R4', title: 'Part 4: Reading for Viewpoints', mins: 13,
  heading: 'Read the following article.',
  text: '<h4>Free buses: who really pays?</h4>' +
    '<p>Eighteen months ago, the city of Brandt Harbour, New Brunswick, took the fare boxes off all its buses. Since then, anyone has been able to get on and ride, at any time of day, without paying. The council promised to look at the plan again this fall, before it prepares next year’s budget, and people in the city have started to take sides.</p>' +
    '<p>Councillor Ines Fontaine, who first suggested the idea, points out that almost twice as many people now take the bus. But that is not what makes her proud. “One man told me that he used to visit his wife in the hospital twice a week, because he couldn’t pay for more trips than that,” she says. “Now he goes every day. That’s why we did this.” She admits that few drivers have left their cars at home. Most of the new passengers used to walk, or did not go out at all.</p>' +
    '<p>That last point bothers Grant Whitcombe, who owns a flower delivery company. To replace the money from fares, the city raised its taxes on businesses. “They told us that there would be less traffic,” he says. “My vans are still stuck in it every morning, and now I’m paying for the buses as well.” Whitcombe has nothing against free rides for students, seniors and people with low incomes. Everyone else, he says, can afford a ticket.</p>' +
    '<p>Dr. Owen Marchetti, who studies transportation at a university in Nova Scotia, is not surprised that drivers have not changed their habits. “When we ask people why they don’t take the bus, they rarely talk about the price,” he says. “They tell us that it doesn’t come often enough.” If a city has money for only one improvement, he would spend it on more buses, not on free ones. In Brandt Harbour, he adds, some morning buses are now so crowded that they drive past people who are waiting at the stop.</p>' +
    '<p>City staff are studying several other plans, including free rides on weekends only and a fare of one dollar. Fontaine says that she will read every one of them with interest. She has just one condition: nobody should have to stay home because of the price of a ticket. “If someone can show me a better way to do that,” she says, “I’ll be the first to vote for it.”</p>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the article.', items: [
    { n: 29, q: 'What changed in Brandt Harbour eighteen months ago?', o: ['The city bought larger buses.', 'The buses began to run at night.', 'The price of a ticket went up.', 'The buses became free for everyone.'], a: 'D', skill: 'detail', why: 'The city took away the fare boxes, and “anyone has been able to get on and ride” without paying.' },
    { n: 30, q: 'What is Ines Fontaine proudest of?', o: ['There are fewer cars on the roads.', 'The buses are carrying more passengers.', 'People with little money can travel more.', 'The city has found new money for buses.'], a: 'C', skill: 'attitude', why: 'She tells the story of a man who could not pay for more trips and now goes every day. “That’s why we did this.” The number of passengers “is not what makes her proud.”' },
    { n: 31, q: 'What does Grant Whitcombe believe?', o: ['Only some people should ride for free.', 'Everyone should have to buy a ticket.', 'The city should build wider roads.', 'Businesses should not pay any taxes.'], a: 'A', skill: 'attitude', why: 'He has “nothing against free rides for students, seniors and people with low incomes,” but he thinks everyone else can afford a ticket.' },
    { n: 32, q: 'What would Dr. Marchetti do with money for one improvement?', o: ['make tickets cheaper', 'run buses more often', 'build more bus stops', 'help drivers with their costs'], a: 'B', skill: 'attitude', why: 'People tell him that the bus “doesn’t come often enough,” so he would spend the money “on more buses, not on free ones.”' },
    { n: 33, q: 'What does the last paragraph suggest about Ines Fontaine?', o: ['She is sorry that she suggested the idea.', 'She will vote against any change to the plan.', 'She wants everyone to pay one dollar.', 'She is willing to accept a different plan.'], a: 'D', skill: 'infer', why: 'If there is a better way to help people travel, she says, “I’ll be the first to vote for it.”' }
  ] },
  { type: 'cloze', ins: 'The following is a comment by a visitor to the website page. Complete the comment by choosing the best option to fill in each blank.',
    html: '<div class="pm-mail"><p>I’ve taken the bus to work in Brandt Harbour for eleven years, so I was delighted when it became [[34]]. These days, I’m not so sure that it was a good idea. Twice last week, my bus was so [[35]] that it didn’t even stop for me. I have a steady job, so I agree with Mr. Whitcombe that people like me could [[36]]. But I would want the money to be used for [[37]], as Dr. Marchetti suggests. And when the council votes, I hope that it will remember [[38]]. For some of them, the last eighteen months have changed everything.</p><p>&mdash; Colleen B., Brandt Harbour</p></div>',
    items: [
    { n: 34, o: ['free', 'faster', 'quieter', 'more expensive'], a: 'A', skill: 'cloze', why: 'The change that the article describes is that people can ride “without paying.”' },
    { n: 35, o: ['old', 'full', 'early', 'empty'], a: 'B', skill: 'cloze', why: 'The article says that some buses are “so crowded that they drive past people who are waiting.”' },
    { n: 36, o: ['drive to work', 'walk more often', 'ride only on weekends', 'pay for our tickets'], a: 'D', skill: 'cloze', why: 'Whitcombe says that people who do not have low incomes “can afford a ticket.”' },
    { n: 37, o: ['new fare boxes', 'lower business taxes', 'more frequent buses', 'free weekend rides'], a: 'C', skill: 'cloze', why: 'Dr. Marchetti would spend the money on more buses, because people say they do not come “often enough.”' },
    { n: 38, o: ['the drivers in traffic', 'the people with low incomes', 'the owners of businesses', 'the staff at city hall'], a: 'B', skill: 'cloze', why: 'The free buses “changed everything” for people like the man who could not pay to visit the hospital every day.' }
  ] }
  ]
}
] },

/* ============================ WRITING ============================ */
writing: [
{ id: 'W1', title: 'Task 1: Writing an Email', mins: 27, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>You registered and paid for an evening photography course at a college in your city. The course starts in two weeks. However, your employer has just changed your work schedule, and you can no longer attend on those evenings.</p><p><b>Write an email to the college’s registration office in about 150&ndash;200 words. Your email should do the following things:</b></p><ul><li>Give details about the course that you registered for.</li><li>Explain why you cannot attend.</li><li>Say what you would like the college to do.</li></ul>' },
{ id: 'W2', title: 'Task 2: Responding to Survey Questions', mins: 26, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>Your employer wants all employees to learn new computer skills this year and is asking them which type of training they prefer.</p><div class="pm-opts2"><div><b>Option A</b><p>Online lessons that employees complete on their own, whenever they have some free time during the work week.</p></div><div><b>Option B</b><p>A full-day workshop with an instructor every two months, which employees attend together at the office.</p></div></div><p><b>Choose the option that you prefer. Explain the reasons for your choice. Write about 150&ndash;200 words.</b></p>' }
],

/* ============================ SPEAKING ============================ */
/* Real CELPIP-General Speaking has 8 tasks. This test has Tasks 1 to 4. Prep and speaking times match the real tasks. */
speaking: [
{ id: 'S1', title: 'Task 1: Giving Advice', prep: 30, speak: 90,
  q: 'A friend of yours has just bought a used car and will soon be driving in snow and ice for the first time. Your friend feels very nervous about it. Advise your friend on how to get ready for driving in the winter.' },
{ id: 'S2', title: 'Task 2: Talking about a Personal Experience', prep: 30, speak: 60,
  q: 'Talk about a family celebration that you remember well. What were you celebrating, what did you do, and why do you still remember it?' },
{ id: 'S3', title: 'Task 3: Describing a Scene', prep: 30, speak: 60, scene: true,
  q: 'Describe some things that are happening in the picture below as well as you can. The person you are speaking to cannot see the picture.' },
{ id: 'S4', title: 'Task 4: Making Predictions', prep: 30, speak: 60, scene: true,
  q: 'In this picture, what do you think will most probably happen next?' }
]
};
/* scene set by install */
window.PE_TEST.scene = "<img class=\"pm-scene\" src=\"/assets/mock-celpip/scenes/4.webp\" width=\"1200\" height=\"675\" alt=\"Moving day outside a house. Dark rain clouds are coming.\" decoding=\"async\">";
/* What the picture shows, for the AI marker only. */
window.PE_TEST.sceneText = "Moving day outside a yellow house. Dark clouds and rain are coming from the left towards an open moving truck full of boxes. A tall leaning stack of boxes stands on the grass beside the truck and is about to fall, and an orange cat is climbing out of an open box at the bottom. A smiling neighbour in a red top walks up with a plate of cookies. Two movers, a man in a blue cap walking backwards and a woman on the porch steps, carry a green sofa; the man is about to step on a skateboard. On the right a man on a ladder hangs up or takes down a plant on the porch. A girl on a red bicycle is looking away from the road, and a basketball is rolling towards her front wheel.";
