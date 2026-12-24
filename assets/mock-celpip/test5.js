/* PrepEve CELPIP-General Practice Test 5.
   Original content written by PrepEve in the format of the computer-delivered CELPIP-General test.
   It is not official CELPIP material and is not connected to Paragon Testing Enterprises.
   Listening scripts are kept as data (speaker key + text) so that recorded audio can be added later:
   put files named after each section's "clip" (e.g. l1s1.mp3) in the folder set in "audio" and they play instead of browser speech. */
window.PE_TEST = {
id: 'celpip-5',
title: 'PrepEve CELPIP Practice Test 5',
audio: '',            /* e.g. '/assets/mock-celpip/audio/t5/' once recordings exist */
scene: '<img src="/assets/mock-celpip/scenes/5.webp" alt="A busy scene with many people doing different things" width="1200" height="675">',
sceneText: '',

/* ============================ LISTENING ============================ */
/* Real CELPIP-General Listening has 6 parts and 38 questions. This test has Parts 1 to 4 (24 questions). */
listening: {
narrator: { name: 'Narrator', g: 'M' },
parts: [
{
  id: 'L1', title: 'Part 1: Listening to Problem Solving',
  intro: 'Listening Part 1: Listening to Problem Solving. In this part, you will hear a conversation in three sections. You will hear each section only once. After each section, you will answer two or three questions.',
  context: 'It is Sunday morning. Nadia has found a cat in her garage, and she is calling her friend Paul.',
  speakers: { N: { name: 'Nadia', g: 'F' }, P: { name: 'Paul', g: 'M' } },
  sections: [
  { clip: 'l1s1', script: [
    ['N', 'Paul, you know a lot about cats. Can I ask you something? There’s one in my garage, and I have no idea what to do with it.'],
    ['P', 'A cat? How did it get in?'],
    ['N', 'I was fixing my bike last night, and I forgot to close the door when I went to bed. This morning I heard a noise behind the winter tires, and there it was. It’s orange, with four white feet, and it’s very friendly.'],
    ['P', 'Is it wearing a collar?'],
    ['N', 'No. But its fur is clean and shiny, and it isn’t thin at all. When I opened a can of tuna, it came over and sat on my foot.'],
    ['P', 'That’s not a wild cat, then. Somebody has been feeding it and brushing it every day.'],
    ['N', 'That’s what I thought.'],
    ['P', 'You could always keep it, you know. You’ve been talking about getting a cat since I met you!'],
    ['N', 'I’d love to. Honestly, it’s the sweetest thing. But it isn’t mine, Paul. If I lost my cat, I’d want it back the same day. Somebody out there is probably looking for it right now.']
  ], answerSecs: 90, qs: [
    { n: 1, q: 'How did the cat get into the garage?', o: ['It followed Nadia’s bike.', 'It climbed through a window.', 'The door was open all night.', 'Somebody left it there.'], a: 'C', skill: 'detail', why: 'Nadia was fixing her bike and “forgot to close the door” when she went to bed.' },
    { n: 2, q: 'Why does Paul think that the cat has a home?', o: ['It is wearing a collar.', 'It is not afraid of noise.', 'It is still quite young.', 'It has been well cared for.'], a: 'D', skill: 'infer', why: 'The cat is clean and not thin. Paul says, “Somebody has been feeding it and brushing it every day.” It has no collar.' },
    { n: 3, q: 'How does Nadia feel about keeping the cat?', o: ['She does not want to have a pet.', 'She would like to, but thinks it is wrong.', 'She is afraid that it will cost too much.', 'She wants to talk to her family first.'], a: 'B', skill: 'attitude', why: 'Nadia says, “I’d love to,” but the cat is not hers and somebody is probably looking for it.' }
  ] },
  { clip: 'l1s2', script: [
    ['P', 'OK, so the first thing to do is find a vet. Most pet cats have a microchip, a tiny thing under the skin with a number on it. A vet can read the number in two seconds, and it leads straight to the owner.'],
    ['N', 'Really? There’s a clinic on Pine Street, just around the corner. Hang on, let me look at their hours. … Oh. They don’t open until eight tomorrow.'],
    ['P', 'What about the emergency clinic by the highway?'],
    ['N', 'That one’s open, but it’s a hundred and fifty dollars just to walk in! This isn’t an emergency. The cat can stay with me for one night.'],
    ['P', 'That’s true. Do you have something to carry it in?'],
    ['N', 'I was going to use my laundry basket, with a towel over the top.'],
    ['P', 'Oh, please don’t. The first time a dog barks, that cat will be out and up a tree. I still have a proper carrier from when I had Mimi. I’ll bring it over this afternoon.'],
    ['N', 'You’re a star. What should I give it to eat? I don’t have any cat food.'],
    ['P', 'Tuna is fine for a day. And give it water, not milk. Milk makes a lot of cats sick.']
  ], answerSecs: 90, qs: [
    { n: 4, q: 'How can a vet help Nadia?', o: ['by reading the number on a microchip', 'by keeping the cat for one night', 'by telling her what the cat should eat', 'by putting a collar on the cat'], a: 'A', skill: 'detail', why: 'Paul says a vet can read the number on the microchip “in two seconds,” and it leads to the owner.' },
    { n: 5, q: 'Why is Nadia going to wait until tomorrow?', o: ['The cat needs time to rest.', 'The clinic near her is closed today.', 'Paul wants to go with her.', 'She does not know where the clinic is.'], a: 'B', skill: 'infer', why: 'The clinic around the corner does not open “until eight tomorrow,” and the emergency clinic is too expensive.' },
    { n: 6, q: 'What is the problem with the laundry basket?', o: ['It is too small for the cat.', 'It is not very clean.', 'The cat could jump out of it.', 'It is too heavy to carry.'], a: 'C', skill: 'detail', why: 'Paul says that if a dog barks, the cat “will be out and up a tree.”' }
  ] },
  { clip: 'l1s3', script: [
    ['P', 'You could look on the neighbourhood website, too. People put up pictures of their lost pets there.'],
    ['N', 'I already did. There’s a black cat and two dogs, but nobody is missing an orange one. Should I put up a picture myself?'],
    ['P', 'Good idea. But don’t say anything about the white feet. If somebody calls, ask them to describe their cat. The real owner will know about the feet.'],
    ['N', 'That’s clever. Otherwise anybody could say that it’s theirs.'],
    ['P', 'Exactly. And don’t put your address on there, just your phone number.'],
    ['N', 'OK. Oh, you should see it now. It’s fast asleep in my bike helmet! This is the perfect moment for a picture. You can’t even see its feet.'],
    ['P', 'Then hurry up, before it wakes up. I’ll see you around three.']
  ], answerSecs: 60, qs: [
    { n: 7, q: 'Why should Nadia not mention the white feet?', o: ['They make the cat less attractive.', 'They are not easy to see.', 'They might only be dirty.', 'They can help her find the real owner.'], a: 'D', skill: 'detail', why: 'Paul says, “The real owner will know about the feet,” so Nadia can use this to check who is telling the truth.' },
    { n: 8, q: 'What will Nadia probably do next?', o: ['take a photo of the cat', 'look at a website', 'go out to buy cat food', 'ride her bike to Paul’s home'], a: 'A', skill: 'infer', why: 'The cat is asleep and Nadia says it is “the perfect moment for a picture.” She has already looked at the website.' }
  ] }
  ]
},
{
  id: 'L2', title: 'Part 2: Listening to a Daily Life Conversation',
  intro: 'Listening Part 2: Listening to a Daily Life Conversation. You will hear a conversation. You will hear it only once. Then you will answer five questions.',
  context: 'Gabriel is in a store that sells glasses. He is talking to Hana, who works there.',
  speakers: { H: { name: 'Hana', g: 'F' }, G: { name: 'Gabriel', g: 'M' } },
  sections: [
  { clip: 'l2', script: [
    ['G', 'Hi. I sat on my glasses this morning. Can you fix them?'],
    ['H', 'Let’s have a look. … Well, the good news is that there isn’t a scratch on the lenses. But this arm has broken right off, and I can’t repair that.'],
    ['G', 'Could you order the same frame and put my lenses in it?'],
    ['H', 'Normally, yes. When did you buy these?'],
    ['G', 'Four years ago, I think. I got them here.'],
    ['H', 'Let me check. … Ah. I’m sorry, the company stopped making that frame last year. But if it’s been four years, you should have your eyes tested before you buy anything new.'],
    ['G', 'You’re right. I’ve been getting headaches at work, too.'],
    ['H', 'Then don’t wait too long. The doctor can see you at four-thirty today.'],
    ['G', 'I have to get my daughter from daycare at four. How about tomorrow?'],
    ['H', 'Tomorrow at noon?'],
    ['G', 'Perfect. That’s my lunch hour.'],
    ['H', 'The test takes about half an hour. But please don’t come by car. The doctor will put drops in your eyes, and everything will be blurry for a while.'],
    ['G', 'OK, I’ll take the bus. The thing is, I can’t see much without my glasses, and I don’t have another pair.'],
    ['H', 'Give them to me for a minute. I’ll put some tape around that arm. It won’t look pretty, but it’ll hold for a few days.'],
    ['G', 'Thank you! How much do I owe you?'],
    ['H', 'Nothing at all. Just bring your insurance card tomorrow. A lot of plans pay for new glasses every two years.']
  ], answerSecs: 150, qs: [
    { n: 9, q: 'What is wrong with Gabriel’s glasses?', o: ['Part of the frame is broken.', 'There is a scratch on a lens.', 'Both of the lenses fell out.', 'The frame is too small for him.'], a: 'A', skill: 'detail', why: 'Hana says that “this arm has broken right off.” The lenses do not have a scratch on them.' },
    { n: 10, q: 'Why can’t Hana put the lenses in a new frame of the same kind?', o: ['The lenses are the wrong size.', 'That frame is no longer made.', 'It would take too long to arrive.', 'Gabriel wants a different colour.'], a: 'B', skill: 'infer', why: 'Hana would normally order the same frame, but “the company stopped making that frame last year.”' },
    { n: 11, q: 'Why can’t Gabriel see the doctor today?', o: ['He has a bad headache.', 'He has to go back to work.', 'The doctor has no time today.', 'He has to pick up his daughter.'], a: 'D', skill: 'detail', why: 'The doctor is free at four-thirty, but Gabriel has to get his daughter from daycare at four.' },
    { n: 12, q: 'What does Hana tell Gabriel to do tomorrow?', o: ['eat his lunch before the test', 'come half an hour early', 'leave his car at home', 'choose a new frame first'], a: 'C', skill: 'detail', why: 'Hana says, “please don’t come by car,” because the drops will make everything blurry.' },
    { n: 13, q: 'What does Hana do for Gabriel today?', o: ['She fixes his glasses for a short time.', 'She lends him another pair of glasses.', 'She sends a bill to his insurance plan.', 'She gives him a discount on a frame.'], a: 'A', skill: 'detail', why: 'Hana puts tape around the broken arm, and says “it’ll hold for a few days.”' }
  ] }
  ]
},
{
  id: 'L3', title: 'Part 3: Listening for Information',
  intro: 'Listening Part 3: Listening for Information. You will hear a conversation. You will hear it only once. Then you will answer six questions.',
  context: 'Olivia teaches grade four. She is calling Henry, who organizes school visits to a heritage village, a place where visitors can see how people lived long ago.',
  speakers: { O: { name: 'Olivia', g: 'F' }, H: { name: 'Henry', g: 'M' } },
  sections: [
  { clip: 'l3', script: [
    ['H', 'Good morning, Stonefield Heritage Village. This is Henry.'],
    ['O', 'Hi, Henry. My name is Olivia, and I teach grade four. I’d like to bring my class for a day in October. There are twenty-six of them.'],
    ['H', 'Wonderful! We have two programs for that age. On the farm, the children feed the animals and make butter. Or they can visit our old schoolhouse, and have a lesson from the year nineteen hundred and five, with a very strict teacher.'],
    ['O', 'Oh, the schoolhouse! They’ll be so nice to me afterwards.'],
    ['H', 'Ha! The only thing is that it’s one little room, with twenty desks. So we’d make two groups. One has the lesson in the morning, while the other one learns to bake bread, and after lunch they change places.'],
    ['O', 'That’s even better. How much is it?'],
    ['H', 'It’s nine dollars for each child. You need to bring one adult for every eight children, but the adults don’t pay.'],
    ['O', 'I’m sure I can find some parents. What happens if the weather is bad?'],
    ['H', 'We’re open in rain, wind, everything. The only time we cancel is when there’s a big storm and the police close the roads. But most of our buildings have no heating, just like in the old days, and the paths get muddy. So warm jackets and boots, please.'],
    ['O', 'I’ll tell them. And where can we have lunch?'],
    ['H', 'There’s a hall with tables. We don’t sell any food, so everyone has to bring their own. Some classes bring what children ate back then, just bread, cheese and an apple. You don’t have to, of course.'],
    ['O', 'I love that idea! I’ll put it in my letter to the parents. One or two of the kids are really going to miss their potato chips.'],
    ['H', 'They’ll survive! Now, one thing about safety. The children can touch almost everything here, but not at the blacksmith’s shop. He works with a real fire, so there’s a fence, and everyone has to stay behind it.'],
    ['O', 'I understand. Is Thursday the fifteenth free?'],
    ['H', 'It is. I’ll write your name down, and I’ll email you a form and a map for your bus driver. To keep the date, we need fifty dollars from your school in the next two weeks. You can pay the rest when you get here.'],
    ['O', 'I’ll talk to our office today. Thank you, Henry.']
  ], answerSecs: 180, qs: [
    { n: 14, q: 'Why will Olivia’s class be in two groups?', o: ['Some children prefer the farm.', 'Some children are too young.', 'There are not enough parents.', 'The schoolhouse is small.'], a: 'D', skill: 'detail', why: 'The schoolhouse is “one little room, with twenty desks,” and there are twenty-six children in the class.' },
    { n: 15, q: 'Who does not have to pay for the visit?', o: ['children in grade four', 'groups that come in October', 'adults who come with the class', 'classes with more than twenty children'], a: 'C', skill: 'detail', why: 'Each child pays nine dollars, but “the adults don’t pay.”' },
    { n: 16, q: 'When does the village cancel a visit?', o: ['when a storm closes the roads', 'when the paths are muddy', 'when it is raining', 'when the buildings are cold'], a: 'A', skill: 'detail', why: 'Henry says the only time they cancel is “when there’s a big storm and the police close the roads.”' },
    { n: 17, q: 'What will Olivia probably write in her letter?', o: ['Lunch is included in the price.', 'Children should bring a simple lunch.', 'Children can buy lunch at the village.', 'Parents should bake bread for the class.'], a: 'B', skill: 'infer', why: 'Olivia loves the idea of a lunch of “just bread, cheese and an apple” and says she will put it in her letter. The village does not sell food.' },
    { n: 18, q: 'What does Henry say about the blacksmith’s shop?', o: ['Children have to stand behind a fence.', 'Children can touch most of the tools.', 'Only small groups can go inside.', 'It is the warmest building in the village.'], a: 'A', skill: 'detail', why: 'The blacksmith works with a real fire, “so there’s a fence, and everyone has to stay behind it.”' },
    { n: 19, q: 'What does the school have to do in the next two weeks?', o: ['send a list of names', 'choose another date', 'pay the full price', 'pay part of the money'], a: 'D', skill: 'detail', why: 'To keep the date, the school needs to pay “fifty dollars” in the next two weeks. The rest is paid on the day of the visit.' }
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
    ['N', 'In local news, people in the mountain town of Cedar Pass are about to get new garbage bins, and they are made to keep out some very clever visitors. Starting on Monday, the town will deliver two thousand bear-proof bins, one for every house.'],
    ['N', 'Last year, bears were seen in Cedar Pass more than ninety times, mostly on garbage day. The new bins are made of thick plastic, and they have a metal lock that opens only when a person reaches under a small handle. Before the town ordered them, it sent a few to a wildlife park, where three hungry bears had a whole hour to try to get inside. One of them sat on the lid, but the lock did not open.'],
    ['N', 'Wildlife officer Renée Carling says that the bins will protect the bears as much as the people. “When a bear finds an easy meal in somebody’s garbage, it comes back the next night, and the night after that,” Carling said. “In the end, we have to move it far away from its home. If there’s nothing to eat, it just goes back to the forest.”'],
    ['N', 'The bins are free. Until the end of June, anyone who still puts garbage out in ordinary bags will simply get a reminder. From the first of July, however, it will cost them a hundred dollars.'],
    ['N', 'Some older residents say that the lock is hard to open with stiff fingers. The town has a second type of bin, with a bigger handle, and anyone can ask for it by calling the town office.'],
    ['N', 'Carling also reminds residents to clean their barbecues and to pick ripe fruit from their trees. As she puts it, a locked bin does not help much if dinner is waiting in the backyard.']
  ], answerSecs: 150, qs: [
    { n: 20, q: 'What is the news item mainly about?', o: ['a wildlife park near a mountain town', 'bins that bears are not able to open', 'a bear that was moved to the forest', 'a new day for garbage collection'], a: 'B', skill: 'gist', why: 'The report is about the “bear-proof bins” that the town is giving to every house. The wildlife park is only where they were tested.' },
    { n: 21, q: 'How were the bins tested?', o: ['A few families used them at home.', 'They were left in the forest overnight.', 'Some bears tried to get into them.', 'Wildlife officers tried to break them.'], a: 'C', skill: 'detail', why: 'At a wildlife park, “three hungry bears had a whole hour to try to get inside.”' },
    { n: 22, q: 'According to Renée Carling, why do bears keep coming back?', o: ['They have found food there before.', 'They have lost their homes in the forest.', 'They are no longer afraid of people.', 'They are looking for their young.'], a: 'A', skill: 'detail', why: 'Carling says that when a bear finds “an easy meal,” it comes back the next night.' },
    { n: 23, q: 'What will change on the first of July?', o: ['The new bins will be delivered.', 'People will have to buy their bins.', 'People will begin to get reminders.', 'Using ordinary bags will cost money.'], a: 'D', skill: 'detail', why: 'From the first of July, putting garbage out in ordinary bags “will cost them a hundred dollars.” Reminders are only until the end of June.' },
    { n: 24, q: 'What can people do if they have trouble with the lock?', o: ['leave the bin open', 'keep their old bin', 'ask for another type of bin', 'get help from a neighbour'], a: 'C', skill: 'detail', why: 'There is “a second type of bin, with a bigger handle,” and people can ask for it at the town office.' }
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
  text: '<div class="pm-mail"><p class="pm-mail-h"><b>From:</b> Harriet Olsen<br><b>To:</b> Anton Petrov, Blue Heron Movers<br><b>Subject:</b> Our move on May 14</p>' +
    '<p>Dear Mr. Petrov,</p>' +
    '<p>Your company moved my family from Guelph to Kingston on May 14. I would like to begin by saying that your two movers, Sunil and Jake, were wonderful. They got our piano down three flights of stairs without a scratch, and they wrapped my grandmother’s dishes so well that not one of them was broken.</p>' +
    '<p>Unfortunately, the rest of the day did not go so well. I booked the truck for 8:00 a.m., and it arrived at 10:40. Nobody called to tell us that it would be late. When I phoned your office, I waited for twenty minutes, and then the line went dead. As a result, we did not reach Kingston until nine o’clock at night. The beds were still in pieces, and the children were exhausted, so we all went to a hotel. That cost us $160.</p>' +
    '<p>The second problem is our kitchen table. When it came off the truck, one of the legs was cracked. Sunil noticed it right away. He took a picture of it and made a note on the form that we both signed, so there should be no question about when it happened. A carpenter here in Kingston can repair it for $90.</p>' +
    '<p>I don’t think it would be fair to ask for all our money back, and I’m not going to do that. However, I believe that your company should pay for the hotel and for the repair. I have attached the bill from the hotel and a letter from the carpenter with the price.</p>' +
    '<p>Some friends of ours are also moving to Kingston in August, and they have asked me which company they should use. After watching Sunil and Jake at work, I would like to say yours. I hope that your answer will make that possible.</p>' +
    '<p>I look forward to hearing from you before June 10.</p>' +
    '<p>Yours sincerely,<br>Harriet Olsen</p></div>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the message.', items: [
    { n: 1, q: 'Why is Harriet writing to Mr. Petrov?', o: ['to cancel a move that she booked', 'to ask about prices for a move in August', 'to ask for money after some problems', 'to complain about two of his employees'], a: 'C', skill: 'gist', why: 'Harriet describes two problems and says that the company “should pay for the hotel and for the repair.” She praises the two movers.' },
    { n: 2, q: 'What does Harriet think of Sunil and Jake?', o: ['They were friendly but slow.', 'They were careful with her things.', 'They needed more help on the stairs.', 'They should have called her that morning.'], a: 'B', skill: 'infer', why: 'They moved the piano “without a scratch” and wrapped the dishes so well that none were broken.' },
    { n: 3, q: 'Why did the family go to a hotel?', o: ['The truck had not arrived in Kingston.', 'They did not have the keys to their home.', 'The children wanted to go there.', 'There was nowhere to sleep in their home.'], a: 'D', skill: 'infer', why: 'It was nine at night and “the beds were still in pieces,” so nobody could sleep at home.' },
    { n: 4, q: 'How can Harriet show that the movers damaged the table?', o: ['It was written on a form that day.', 'The carpenter took a picture of it.', 'She still has the broken leg.', 'She phoned the office about it.'], a: 'A', skill: 'detail', why: 'Sunil took a picture and “made a note on the form that we both signed.”' },
    { n: 5, q: 'What does Harriet want the company to pay for?', o: ['the full price of the move', 'a hotel and a repair', 'a new kitchen table', 'some broken dishes'], a: 'B', skill: 'detail', why: 'Harriet asks the company to pay “for the hotel and for the repair.” She is not asking for all the money back.' },
    { n: 6, q: 'Why does Harriet mention her friends?', o: ['They had the same problems with the company.', 'They can prove that the truck was late.', 'They might become customers of the company.', 'They would like to work for the company.'], a: 'C', skill: 'infer', why: 'Her friends are moving in August and want to know “which company they should use.” A good answer could bring the company new business.' }
  ] },
  { type: 'cloze', ins: 'Here is a response to the message. Complete the response by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Dear Ms. Olsen,</p><p>Thank you for your message, and please accept our apologies. The truck had a flat tire that morning, and only one person was in the office. Still, somebody should have [[7]].</p><p>I have read the form that you signed and looked at the picture. It is clear that [[8]], and we would like to put this right. We will pay for both the hotel and the carpenter, so you will receive [[9]] from us within ten days.</p><p>I have also shown your message to [[10]]. They were very proud of what you said, especially about the piano!</p><p>Finally, if your friends decide to move with us [[11]], we will be happy to give them 10% off.</p><p>Yours sincerely,<br>Anton Petrov</p></div>',
    items: [
    { n: 7, o: ['told you about the delay', 'helped you with the piano', 'booked a hotel for you', 'signed the form'], a: 'A', skill: 'cloze', why: 'Harriet complained that “nobody called to tell us that it would be late.”' },
    { n: 8, o: ['the truck arrived on time', 'the table was already old', 'we damaged your table', 'you did not sign the form'], a: 'C', skill: 'cloze', why: 'The picture and the form show that the table leg was cracked when it “came off the truck,” and the company wants to pay.' },
    { n: 9, o: ['$90', '$100', '$160', '$250'], a: 'D', skill: 'cloze', why: 'The company will pay for both: $160 for the hotel + $90 for the carpenter = $250.' },
    { n: 10, o: ['your carpenter', 'Sunil and Jake', 'the hotel manager', 'our office staff'], a: 'B', skill: 'cloze', why: 'Harriet praised Sunil and Jake for the way they moved the piano, so they are the people who are proud.' },
    { n: 11, o: ['this summer', 'before June 10', 'next spring', 'to Guelph'], a: 'A', skill: 'cloze', why: 'Harriet’s friends are moving to Kingston in August, which is in the summer.' }
  ] }
  ]
},
{
  id: 'R2', title: 'Part 2: Reading to Apply a Diagram', mins: 9,
  heading: 'Read the following information about getting to an airport.',
  text: '<div class="pm-diag"><p class="pm-diag-t">Getting to Ridgeway Airport</p><div class="pm-diag-g">' +
    '<div class="pm-dc"><b>City Express</b><dl><dt>Starts at</dt><dd>Central Station</dd><dt>Leaves at</dt><dd>:00 and :30 every hour</dd><dt>Trip time</dt><dd>40 minutes</dd><dt>Adult fare</dt><dd>$18</dd></dl></div>' +
    '<div class="pm-dc"><b>Campus Line</b><dl><dt>Starts at</dt><dd>University Gate</dd><dt>Leaves at</dt><dd>:15 every hour</dd><dt>Trip time</dt><dd>55 minutes</dd><dt>Adult fare</dt><dd>$12</dd></dl></div>' +
    '<div class="pm-dc"><b>Westpark Bus</b><dl><dt>Starts at</dt><dd>Westpark Mall</dd><dt>Leaves at</dt><dd>:00 every hour</dd><dt>Trip time</dt><dd>30 minutes</dd><dt>Adult fare</dt><dd>$15</dd></dl><p>Free parking at the mall for up to 7 days.</p></div>' +
    '<div class="pm-dc"><b>Door-to-Door Van</b><dl><dt>Starts at</dt><dd>Your home</dd><dt>Leaves at</dt><dd>Any time, day or night</dd><dt>Trip time</dt><dd>45 minutes</dd><dt>Price</dt><dd>$65 for up to 5 people</dd></dl></div>' +
    '</div><p class="pm-note" style="margin:8px 0 0">Buses run from 5:00 a.m. to 10:00 p.m., in both directions. Children under 12 pay half price on all buses. Bicycles: $5.</p></div>',
  groups: [
  { type: 'cloze', ins: 'Read the following email about the trip to the airport. Complete the email by filling in the blanks. Select the best choice for each blank from the drop-down menu.',
    html: '<div class="pm-mail"><p>Hi Theo,</p><p>Our flight on Tuesday leaves at 10:45 a.m., so we need to be at the airport by 8:45 at the latest. My first idea was to leave our car at the mall and take the [[12]] from there, because parking is free. But we’ll be away for nine days, and cars can stay there for only [[13]]. The van would be the easiest choice, but it’s also the most expensive one.</p><p>So how about the Campus Line? The University Gate is only a short walk from our house. Milo and Lucy are both under 12, so the four of us would pay just [[14]]. The last bus that gets us there in time leaves at [[15]], which is not too early for the children. Remember that you’re taking your bicycle, so we’ll have to [[16]].</p><p>Coming home will be different, because we don’t land until 11:20 at night. I’ll look at the list again and arrange something for that.</p><p>I’m going to buy the bus tickets online tonight. The ticket machine at the University Gate was broken the last two times I was there, and I don’t want any surprises on Tuesday. Could you ask Mrs. Lam next door to water our plants while we’re away?</p><p>Bianca</p></div>',
    items: [
    { n: 12, o: ['City Express', 'Campus Line', 'Door-to-Door Van', 'Westpark Bus'], a: 'D', skill: 'diagram', why: 'The Westpark Bus starts at Westpark Mall, where there is free parking.' },
    { n: 13, o: ['two days', 'a week', 'nine days', 'a month'], a: 'B', skill: 'diagram', why: 'The information says “Free parking at the mall for up to 7 days,” which is a week.' },
    { n: 14, o: ['$36', '$24', '$48', '$54'], a: 'A', skill: 'diagram', why: 'Two adults at $12 are $24, and two children at half price ($6 each) are $12. $24 + $12 = $36.' },
    { n: 15, o: ['6:15', '7:00', '7:15', '8:15'], a: 'C', skill: 'diagram', why: 'The bus leaves at 7:15 and takes 55 minutes, so it arrives at 8:10. The next one, at 8:15, arrives at 9:10, which is too late.' },
    { n: 16, o: ['pay for another adult', 'reserve the van', 'take an earlier bus', 'pay $5 more'], a: 'D', skill: 'diagram', why: 'Under the list, it says “Bicycles: $5.”' }
  ] },
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given.', items: [
    { n: 17, q: 'How will the family probably get home from the airport?', o: ['on the Campus Line', 'on the City Express', 'in the Door-to-Door Van', 'on the Westpark Bus'], a: 'C', skill: 'diagram', why: 'They land at 11:20 p.m. and all the buses stop at 10:00 p.m. The van runs “any time, day or night.”' },
    { n: 18, q: 'What does Bianca ask Theo to do?', o: ['buy the tickets', 'talk to a neighbour', 'water the plants', 'repair a bicycle'], a: 'B', skill: 'detail', why: 'She writes, “Could you ask Mrs. Lam next door to water our plants while we’re away?” Mrs. Lam is the neighbour.' },
    { n: 19, q: 'Why is Bianca going to buy the tickets online?', o: ['The machine at the stop may not work.', 'The tickets are cheaper online.', 'The bus is often full on Tuesdays.', 'The driver does not sell tickets.'], a: 'A', skill: 'infer', why: 'The machine “was broken the last two times” that Bianca was there, and she does not want any surprises.' }
  ] }
  ]
},
{
  id: 'R3', title: 'Part 3: Reading for Information', mins: 10,
  heading: 'Read the following article.',
  text: '<h4>Who decided what time it is?</h4>' +
    '<p><b>A.</b> Until the late nineteenth century, there was no such thing as “Eastern Time” or “Pacific Time.” It was noon when the sun was at its highest point in the sky, and that moment comes a little later as you move west. As a result, the clocks in one town could be several minutes ahead of those in the next. For most people, this was not a problem. They rarely travelled far from home, and the clock on the town hall told them all that they needed to know.</p>' +
    '<p><b>B.</b> Trains changed everything. Passengers who crossed the country had to correct their watches again and again, and a timetable that was right in one city was wrong in the next. In some large stations, several clocks hung side by side, one for each railway company, and travellers had to work out which one to believe. Many of them missed their trains. For the railways, there was a more serious worry. If two drivers did not agree on the time, their trains could end up on the same piece of track.</p>' +
    '<p><b>C.</b> One of the people who fought hardest for a solution was Sandford Fleming, an engineer who came to Canada from Scotland as a young man. He planned railway routes, and he also designed Canada’s first postage stamp. According to a well-known story, he missed a train in Ireland in 1876 because the timetable had “p.m.” where it should have had “a.m.,” and he had to spend the night at the station. Fleming proposed dividing the whole world into twenty-four zones, each one hour apart. He wrote and spoke about the idea for years, although many scientists and governments showed little interest at first.</p>' +
    '<p><b>D.</b> In the end, the railways did not wait for governments. On November 18, 1883, the main railways of North America all moved to a system of standard time zones, and most cities soon did the same. A year later, representatives of about twenty-five countries met in Washington and agreed on a common starting point for time around the world: a line through Greenwich, in England. Today, Canada is divided into six time zones, although there are a few surprises. Clocks in Newfoundland are half an hour ahead of those in Nova Scotia, for example, and most of Saskatchewan keeps the same time all year.</p>',
  groups: [
  { type: 'para', ins: 'Decide which paragraph, A to D, has the information given in each statement below. Select E if the information is not given in any of the paragraphs.', items: [
    { n: 20, q: 'In the past, people decided when it was noon by looking at the sun.', a: 'A', skill: 'locate', why: 'Paragraph A: it was noon “when the sun was at its highest point in the sky.”' },
    { n: 21, q: 'Two parts of Canada have times that are only thirty minutes apart.', a: 'D', skill: 'locate', why: 'Paragraph D: clocks in Newfoundland are “half an hour ahead of those in Nova Scotia.”' },
    { n: 22, q: 'A mistake in a timetable may have led to an important idea.', a: 'C', skill: 'locate', why: 'Paragraph C: Fleming missed a train because the timetable had “p.m.” instead of “a.m.”' },
    { n: 23, q: 'Fleming earned a lot of money from his idea.', a: 'E', skill: 'notgiven', why: 'Paragraph C describes Fleming’s work, but no paragraph says anything about money, so the answer is E.' },
    { n: 24, q: 'Some stations showed more than one time to travellers.', a: 'B', skill: 'locate', why: 'Paragraph B: in some large stations, “several clocks hung side by side.”' },
    { n: 25, q: 'Different local times did not matter much when people stayed close to home.', a: 'A', skill: 'locate', why: 'Paragraph A: this “was not a problem” for most people, because they “rarely travelled far from home.”' },
    { n: 26, q: 'A new plan did not get much support in the beginning.', a: 'C', skill: 'locate', why: 'Paragraph C: many scientists and governments “showed little interest at first.”' },
    { n: 27, q: 'Ships used a different way of telling the time from trains.', a: 'E', skill: 'notgiven', why: 'No paragraph mentions ships. Paragraph B is only about trains, so the answer is E.' },
    { n: 28, q: 'Not having one standard time could make travelling dangerous.', a: 'B', skill: 'locate', why: 'Paragraph B: if two drivers did not agree on the time, their trains “could end up on the same piece of track.”' }
  ] }
  ]
},
{
  id: 'R4', title: 'Part 4: Reading for Viewpoints', mins: 13,
  heading: 'Read the following article.',
  text: '<h4>No cash, please: progress or a step too far?</h4>' +
    '<p>Since January, visitors to the community arena in Tamarack Flats, Saskatchewan, have not been able to use coins or bills. Everything, from skating tickets to hot chocolate, has to be paid for with a card or a phone. In May, the arena’s board will decide whether to make the change permanent, and it has asked residents to send in their opinions.</p>' +
    '<p>Arena manager Corinne Ashby says that the old system was wasting everybody’s time. “Every Saturday night, somebody had to count all the money, lock it up and drive it to a bank forty minutes away,” she says. “Now that person can go home, or help a child to learn to skate.” Lines at the snack bar are shorter, too. Ashby admits that there has been one unwelcome surprise. The snack bar is selling less than it did last winter, because children used to come in with a few coins in their pockets.</p>' +
    '<p>Edwin Marsh, 78, comes to the arena twice a week to watch his grandchildren play hockey. “I have a bank card, and I know how to use it,” he says. “But when I pay with cash, I can see how much I have left.” What annoys him most, however, is how the decision was made. “They didn’t ask anybody. One morning, there was a sign on the door, and that was that.” He says that he would be satisfied if just one counter in the building accepted cash.</p>' +
    '<p>Dr. Lena Whitford, who teaches business at a college in Regina, agrees that going without cash saves time. But she thinks that businesses often forget who is left out. “Everyone talks about seniors, and most of them manage very well,” she says. “I think about teenagers without a bank account, or people who arrived in Canada last week.” She recommends keeping a simple second choice, such as a machine where people can put in cash and get a prepaid card.</p>' +
    '<p>One evening in February, the board saw the problem for itself. The arena’s internet connection failed in the middle of a hockey tournament, and for three hours nobody could buy even a bottle of water. In the end, the staff gave the drinks away. Since that night, two members of the board have asked how much a prepaid card machine would cost.</p>',
  groups: [
  { type: 'mcq', ins: 'Using the drop-down menu, choose the best option according to the information given in the article.', items: [
    { n: 29, q: 'What changed at the arena in January?', o: ['Skating tickets became more expensive.', 'People could no longer pay with cash.', 'The snack bar stopped selling hot chocolate.', 'Visitors needed a member’s card to get in.'], a: 'B', skill: 'detail', why: 'Visitors “have not been able to use coins or bills” since January. They have to pay with a card or a phone.' },
    { n: 30, q: 'Why does Corinne Ashby like the change?', o: ['The staff have more time for other things.', 'The snack bar is making more money.', 'More children are coming to skate.', 'The bank is charging the arena less.'], a: 'A', skill: 'attitude', why: 'Ashby says the old system “was wasting everybody’s time,” and now that person can help a child to skate. The snack bar is selling less, not more.' },
    { n: 31, q: 'What is Edwin Marsh most unhappy about?', o: ['He finds bank cards hard to use.', 'He has to wait in long lines.', 'He spends more than he used to.', 'He was not asked for his opinion.'], a: 'D', skill: 'attitude', why: 'What annoys Marsh most is how the decision was made: “They didn’t ask anybody.” He knows how to use a bank card.' },
    { n: 32, q: 'What does Dr. Whitford recommend?', o: ['teaching seniors how to use cards', 'going back to coins and bills only', 'giving people a way to use their cash', 'helping teenagers to open bank accounts'], a: 'C', skill: 'attitude', why: 'Whitford recommends a machine “where people can put in cash and get a prepaid card.” She says most seniors manage well.' },
    { n: 33, q: 'What does the last paragraph suggest about the board?', o: ['It may be looking for a solution.', 'It has decided to accept cash again.', 'It is angry about the free drinks.', 'It wants to stop holding tournaments.'], a: 'A', skill: 'infer', why: 'Two members “have asked how much a prepaid card machine would cost,” so they are interested, but nothing has been decided.' }
  ] },
  { type: 'cloze', ins: 'The following is a comment by a visitor to the website page. Complete the comment by choosing the best option to fill in each blank.',
    html: '<div class="pm-mail"><p>I was at the arena on the night of the tournament, when [[34]]. My son’s team was very thirsty, and the twenty-dollar bill in my pocket was completely [[35]]! So I know what Dr. Whitford means when she says that this is not just a problem for [[36]]. At the same time, I understand Ms. Ashby. I don’t want her staff to spend their Saturday nights [[37]] again. A machine that gives people a [[38]] in exchange for their cash sounds fair to everyone. If it costs too much, I’m sure that the hockey parents would be happy to sell some cookies to help pay for it. And yes, we would accept coins!</p><p>&mdash; Janelle R., Tamarack Flats</p></div>',
    items: [
    { n: 34, o: ['the snack bar was closed', 'the ice began to melt', 'the internet stopped working', 'the game was cancelled'], a: 'C', skill: 'cloze', why: 'The article says that “the arena’s internet connection failed in the middle of a hockey tournament.”' },
    { n: 35, o: ['lost', 'enough', 'wet', 'useless'], a: 'D', skill: 'cloze', why: 'The arena does not accept coins or bills, so Janelle could not buy anything with the money.' },
    { n: 36, o: ['seniors', 'teenagers', 'newcomers', 'hockey players'], a: 'A', skill: 'cloze', why: 'Dr. Whitford says that “everyone talks about seniors,” but she also thinks about teenagers and newcomers.' },
    { n: 37, o: ['teaching children to skate', 'counting money', 'giving away drinks', 'repairing the internet'], a: 'B', skill: 'cloze', why: 'Before the change, somebody had to “count all the money” and drive it to a bank every Saturday night.' },
    { n: 38, o: ['free ticket', 'bank account', 'bottle of water', 'prepaid card'], a: 'D', skill: 'cloze', why: 'Dr. Whitford’s idea was a machine that takes cash and gives people “a prepaid card.”' }
  ] }
  ]
}
] },

/* ============================ WRITING ============================ */
writing: [
{ id: 'W1', title: 'Task 1: Writing an Email', mins: 27, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>You and your neighbours are organizing a Saturday morning to clean up the park near your homes. About fifty volunteers are going to come, and you will need gloves, garbage bags, drinks and snacks for them.</p><p><b>Write an email to the manager of a local grocery store in about 150&ndash;200 words. Your email should do the following things:</b></p><ul><li>Describe the event.</li><li>Explain why it is important for the neighbourhood.</li><li>Say how you would like the store to help.</li></ul>' },
{ id: 'W2', title: 'Task 2: Responding to Survey Questions', mins: 26, min: 150, max: 200,
  prompt: '<p>Read the following information.</p><p>Your town will be one hundred years old next year. The town council wants to celebrate and is asking residents which idea they prefer.</p><div class="pm-opts2"><div><b>Option A</b><p>Hold a free one-day festival on the main street, with local musicians, food and games for all ages.</p></div><div><b>Option B</b><p>Ask local artists to paint a large picture of the town’s history on the wall of the old fire hall.</p></div></div><p><b>Choose the option that you prefer. Explain the reasons for your choice. Write about 150&ndash;200 words.</b></p>' }
],

/* ============================ SPEAKING ============================ */
/* Real CELPIP-General Speaking has 8 tasks. This test has Tasks 1 to 4. Prep and speaking times match the real tasks. */
speaking: [
{ id: 'S1', title: 'Task 1: Giving Advice', prep: 30, speak: 90,
  q: 'A friend of yours sleeps badly and is tired every day. Your friend often looks at their phone until late at night and drinks a lot of coffee to stay awake at work. Advise your friend on how to sleep better and have more energy.' },
{ id: 'S2', title: 'Task 2: Talking about a Personal Experience', prep: 30, speak: 60,
  q: 'Talk about a gift that was very special to you. Who gave it to you, what was it, and why did it mean so much to you?' },
{ id: 'S3', title: 'Task 3: Describing a Scene', prep: 30, speak: 60, scene: true,
  q: 'Describe some things that are happening in the picture below as well as you can. The person you are speaking to cannot see the picture.' },
{ id: 'S4', title: 'Task 4: Making Predictions', prep: 30, speak: 60, scene: true,
  q: 'In this picture, what do you think will most probably happen next?' }
]
};
/* scene set by install */
window.PE_TEST.scene = "<img class=\"pm-scene\" src=\"/assets/mock-celpip/scenes/5.webp\" width=\"1200\" height=\"675\" alt=\"A campsite beside a lake. Dark clouds are coming.\" decoding=\"async\">";
/* What the picture shows, for the AI marker only. */
window.PE_TEST.sceneText = "A campsite beside a lake, with dark clouds coming from the right. Two children sit by a campfire toasting marshmallows, and the boy's marshmallow has caught fire. A man standing in the water by the dock has caught an old boot on his bent fishing rod. A red canoe is drifting away on the lake with nobody in it. A raccoon on the picnic table is pulling a blue bag of food. A woman with curly hair reads a book in a camping chair, with her back partly to the raccoon, and has not noticed it. A boy points at the tent and laughs. A man in a red checked shirt is struggling to hold up an orange tent that is falling down or being blown by the wind.";
