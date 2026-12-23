/* PrepEve IELTS Mock Test 4 - original content written by PrepEve in the format of the real IELTS test. */
window.PE_TEST = {
id: 4,
title: 'PrepEve IELTS Mock Test 4',
audio: '/assets/mock/audio/t4/',

listening: { parts: [
{
  title: 'Part 1',
  intro: 'You will hear a woman reporting a lost bag to a railway lost property office. First, you have some time to look at questions 1 to 10.',
  groups: [{
    type: 'gap', from: 1, to: 10,
    instructions: 'Complete the form below. Write NO MORE THAN TWO WORDS AND/OR A NUMBER for each answer.',
    html: '<h4>Central Rail &ndash; Lost property report</h4><table class="pe-form"><tr><td>Name:</td><td>Sophie [[1]]</td></tr><tr><td>Phone:</td><td>07946 [[2]]</td></tr><tr><td>Date of journey:</td><td>Tuesday [[3]] October</td></tr><tr><td>Train from:</td><td>[[4]] to Bristol</td></tr><tr><td>Departure time:</td><td>[[5]] a.m.</td></tr><tr><td>Seat:</td><td>coach [[6]]</td></tr><tr><td>Item:</td><td>small [[7]] backpack</td></tr><tr><td>Main contents:</td><td>a laptop and a [[8]]</td></tr><tr><td>Identifying feature:</td><td>a [[9]] attached to the zip</td></tr><tr><td>Collection:</td><td>from the office at [[10]] station</td></tr></table>'
  }],
  answers: {1:['whitlock'],2:['582113','582 113'],3:['14','14th','fourteenth'],4:['reading'],5:['8.45','08.45','8:45'],6:['f'],7:['grey','gray'],8:['passport'],9:['keyring','key ring'],10:['temple meads']},
  script: [
    ['M','Central Rail lost property, how can I help you?'],
    ['F','Hello. I left my bag on a train yesterday and I\u2019m hoping someone has handed it in.'],
    ['M','I\u2019ll take some details. Can I have your name?'],
    ['F','Sophie Whitlock. W, H, I, T, L, O, C, K.'],
    ['M','And a contact number?'],
    ['F','It\u2019s 07946 582113.'],
    ['M','Thank you. When did you travel?'],
    ['F','Yesterday, Tuesday. That was the 14th of October.'],
    ['M','And which train was it?'],
    ['F','I got on at Reading. It was going from London to Bristol, but I only got on at Reading.'],
    ['M','So from Reading to Bristol. What time did it leave?'],
    ['F','It was meant to leave at 8.30 but it was a bit late. I think we left at 8.45.'],
    ['M','We record the departure time from the timetable, so I\u2019ll put the actual time you gave me, 8.45. Do you remember where you were sitting?'],
    ['F','Yes, coach F. I\u2019d booked a seat in coach D, but it was full of people standing, so I moved.'],
    ['M','Coach F. Can you describe the bag?'],
    ['F','It\u2019s a small backpack. It\u2019s grey, not black, which is what most people have.'],
    ['M','And what was inside?'],
    ['F','My laptop, unfortunately, and my passport. There was also a book, but I\u2019m not worried about that.'],
    ['M','Is there anything that would help us identify it?'],
    ['F','There\u2019s a keyring on the zip, shaped like a little bicycle.'],
    ['M','That\u2019s helpful. If it\u2019s found, it will be sent to the office at Bristol Temple Meads station, and you can collect it from there with some ID.'],
    ['F','Temple Meads. Thank you so much.']
  ]
},
{
  title: 'Part 2',
  intro: 'You will hear a guide talking to visitors at an animal sanctuary on its open day. First, you have some time to look at questions 11 to 20.',
  groups: [
    { type: 'mcq', from: 11, to: 14, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:11, q:'The sanctuary was started by', o:['a group of farmers.','a retired vet.','a local charity.']},
      {n:12, q:'Most of the animals at the sanctuary', o:['were rescued from farms.','came from zoos.','were found injured on roads.']},
      {n:13, q:'Visitors are asked not to', o:['take photographs.','feed the animals.','bring dogs.']},
      {n:14, q:'The money raised today will be used to', o:['build a new barn.','pay for medical care.','buy more land.']}
    ]},
    { type: 'match', from: 15, to: 20, instructions: 'What will visitors find at each place on the site? Choose SIX answers from the box and write the correct letter, A\u2013H, next to questions 15\u201320.',
      box: ['A  a talk about birds of prey','B  a gift shop','C  goats that can be stroked','D  a picnic area','E  a play area for children','F  horses and donkeys','G  a caf\u00e9','H  first aid'], letters:'ABCDEFGH',
      items: [{n:15,q:'the old farmhouse'},{n:16,q:'the stables'},{n:17,q:'the orchard'},{n:18,q:'the courtyard'},{n:19,q:'the lake'},{n:20,q:'the main entrance'}] }
  ],
  answers: {11:'B',12:'A',13:'B',14:'C',15:'G',16:'F',17:'D',18:'C',19:'A',20:'H'},
  script: [
    ['M','Good morning, everyone, and welcome to Brook Farm Animal Sanctuary\u2019s open day. I\u2019m Alex, one of the volunteers here.'],
    ['M','The sanctuary was founded twenty years ago, not by a charity as many people think, but by a retired vet, Margaret Hill, who bought the farm when local farmers were selling their land. The charity came later.'],
    ['M','We look after over two hundred animals. A few were found injured on roads, and we have two elderly animals from a zoo that closed, but the great majority came from farms where the owners could no longer care for them.'],
    ['M','A few requests. You\u2019re very welcome to take photographs, and dogs on leads are fine. But please don\u2019t feed the animals, because many of them are on special diets.'],
    ['M','Every penny raised today, from ticket sales, the raffle and so on, is going towards buying the field next to us, so we can give the animals more space. Our medical costs are covered by regular donations, and the barn was rebuilt last year.'],
    ['M','Now, where to go. The old farmhouse has been turned into a caf\u00e9, where you can get lunch. The stables are home to our horses and donkeys. If you\u2019ve brought your own food, the orchard is the perfect picnic area. In the courtyard you\u2019ll find our friendly goats, which children are welcome to stroke. Down by the lake, at two o\u2019clock, there\u2019s a talk about birds of prey, with a live owl. And if anyone feels unwell or has an accident, the first aid team is based at the main entrance.']
  ]
},
{
  title: 'Part 3',
  intro: 'You will hear two business students, Nadia and Ben, discussing a case study about a coffee shop chain. First, you have some time to look at questions 21 to 30.',
  groups: [
    { type: 'mcq', from: 21, to: 24, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:21, q:'Why did the company first become successful?', o:['It had lower prices than competitors.','It focused on high-quality coffee.','It opened in busy railway stations.']},
      {n:22, q:'What went wrong when the company expanded abroad?', o:['It chose the wrong locations.','It did not adapt its menu.','It could not find good staff.']},
      {n:23, q:'Ben thinks the company\u2019s biggest mistake was', o:['growing too quickly.','spending too much on advertising.','ignoring customer complaints.']},
      {n:24, q:'Nadia and Ben agree that the case study', o:['is too long.','lacks financial data.','is out of date.']}
    ]},
    { type: 'match', from: 25, to: 30, instructions: 'What do the students decide about each part of their assignment? Write the correct letter, A, B or C, next to questions 25\u201330.',
      box: ['A  Nadia will do it','B  Ben will do it','C  they will do it together'], letters:'ABC',
      items: [{n:25,q:'research on competitors'},{n:26,q:'interviews with customers'},{n:27,q:'financial analysis'},{n:28,q:'writing the recommendations'},{n:29,q:'preparing the slides'},{n:30,q:'checking the final draft'}] }
  ],
  answers: {21:'B',22:'B',23:'A',24:'B',25:'A',26:'C',27:'B',28:'C',29:'A',30:'B'},
  script: [
    ['F','So, Ben, what did you make of the coffee shop case study?'],
    ['M','It\u2019s interesting. I assumed they\u2019d started by being cheaper than everyone else, but actually their prices were quite high.'],
    ['F','Right. Their success came from the quality of the coffee. They roasted their own beans, which nobody else did at the time. The railway station shops only came much later.'],
    ['M','And then the problems began when they opened abroad.'],
    ['F','Yes, though the locations were good, and they managed to hire excellent staff. The real issue was that they served exactly the same menu everywhere, even where people had very different tastes.'],
    ['M','For me, though, the biggest mistake was the speed. They opened three hundred shops in two years. Advertising wasn\u2019t the issue, and they did respond to complaints, but they simply grew too fast to manage.'],
    ['F','That\u2019s fair. What did you think of the case study itself?'],
    ['M','The length is fine, and it\u2019s fairly recent. My problem is that there are hardly any figures on costs or profits.'],
    ['F','I agree. We\u2019ll have to find some financial data ourselves. Let\u2019s divide up the work. I could research the competitors.'],
    ['M','Great. What about the customer interviews?'],
    ['F','That\u2019s a lot of work. Shall we do those together?'],
    ['M','Yes, good idea. I\u2019m happy to do the financial analysis, since I\u2019m taking the accounting module.'],
    ['F','And the recommendations are the most important part, so we should write those together too.'],
    ['M','Agreed. Would you prepare the slides? You\u2019re better at design than me.'],
    ['F','Sure. And could you check the final draft? You always spot my mistakes.'],
    ['M','No problem, I\u2019ll do that.']
  ]
},
{
  title: 'Part 4',
  intro: 'You will hear part of a lecture about bird migration. First, you have some time to look at questions 31 to 40.',
  groups: [{
    type: 'gap', from: 31, to: 40,
    instructions: 'Complete the notes below. Write ONE WORD ONLY for each answer.',
    html: '<h4>Bird migration</h4><p><b>Background</b></p><ul><li>around 40% of bird species migrate</li><li>the main reason is to find [[31]] and safe places to breed</li></ul><p><b>Preparing to migrate</b></p><ul><li>birds eat large amounts and store energy as [[32]]</li><li>some birds can double their body [[33]]</li></ul><p><b>Navigation</b></p><ul><li>young birds use the position of the [[34]] during the day</li><li>at night, some species use the [[35]]</li><li>birds may detect the Earth&rsquo;s [[36]] field</li><li>older birds also recognise features such as rivers and [[37]]</li></ul><p><b>Threats</b></p><ul><li>bright city [[38]] confuse birds at night</li><li>loss of wetland [[39]] where birds rest and feed</li></ul><p><b>Research</b></p><ul><li>tiny [[40]] attached to birds now track their journeys</li></ul>'
  }],
  answers: {31:['food'],32:['fat'],33:['weight'],34:['sun'],35:['stars'],36:['magnetic'],37:['mountains','coastlines'],38:['lights'],39:['habitats','habitat'],40:['trackers','tags','devices']},
  script: [
    ['M','Today\u2019s topic is one of the great mysteries of the natural world: bird migration. Around forty per cent of bird species migrate, and some travel tens of thousands of kilometres a year.'],
    ['M','Why do they do it? Essentially, birds move to where food is plentiful and where they can breed safely. In the northern summer, long days produce huge numbers of insects, but in winter that food disappears.'],
    ['M','Migration requires careful preparation. In the weeks before they leave, birds eat enormous amounts and store the energy as fat, which is a far more efficient fuel than muscle. Some small birds can actually double their body weight before setting off.'],
    ['M','So how do they find their way? Experiments have shown that birds use several methods. Young birds rely on the position of the sun during the day. Many species that fly at night use the stars; when scientists placed birds in a planetarium and moved the artificial sky, the birds changed direction. There is also strong evidence that birds can detect the Earth\u2019s magnetic field, which acts like a built-in compass. Older, more experienced birds also recognise landmarks, such as rivers and mountains.'],
    ['M','Unfortunately, migration is becoming more dangerous. Many birds fly at night, and bright city lights confuse them, causing them to circle buildings until they are exhausted. Another serious problem is the loss of wetland habitats, where birds stop to rest and feed during long journeys.'],
    ['M','Our understanding is improving rapidly, however. Until recently, scientists could only follow large birds. Now, tiny trackers weighing less than a gram can be attached even to small songbirds, recording their journeys in remarkable detail.']
  ]
}
]},

readingA: { passages: [
{
  title: 'Reading Passage 1',
  heading: 'The plastic tide',
  text: '<p>Since the 1950s, humans have produced more than eight billion tonnes of plastic, and around half of it has been made in the last twenty years. Plastic is cheap, light, strong and easy to shape, qualities that have made it essential to modern life, from food packaging to medical equipment. But the same durability that makes plastic so useful also makes it a serious environmental problem. Most plastics do not biodegrade; instead, they break into smaller and smaller pieces that can remain in the environment for hundreds of years.</p><p>A significant share of this waste ends up in the oceans. Estimates vary widely, but scientists believe that somewhere between four and twelve million tonnes of plastic enter the sea every year. Much of it is carried there by rivers, particularly in countries where waste collection systems have not kept pace with rapid economic growth. Fishing is another major source: abandoned nets and lines, sometimes called \u201cghost gear\u201d, continue to trap fish, turtles and seabirds long after they have been lost.</p><p>Ocean currents gather floating plastic into five large circulating systems known as gyres. The most famous of these areas, often called the Great Pacific Garbage Patch, lies between Hawaii and California. Popular images suggest a solid island of rubbish, but the reality is rather different. Much of the plastic is made up of tiny fragments, spread through the upper layers of the water, that cannot be seen from a ship or a satellite. A 2018 study estimated that the patch contained around 80,000 tonnes of plastic, and that nearly half of its mass came from fishing nets.</p><p>Fragments smaller than five millimetres are classified as microplastics. Some are produced deliberately, such as the tiny beads once added to face scrubs and toothpaste, which many countries have now banned. Most, however, come from the breakdown of larger items or from synthetic clothing, which releases fibres every time it is washed. Microplastics have been found almost everywhere scientists have looked, from deep-sea sediments to Arctic ice, and in the bodies of animals at every level of the food chain.</p><p>The effects on marine life can be severe. Larger animals may become entangled in plastic or mistake it for food. Seabirds have been found with stomachs so full of plastic that there is no room for real food. The impact of microplastics is less clear. Laboratory studies have shown that they can harm the growth and reproduction of small creatures such as plankton, but researchers are still debating how far these results apply in the open ocean, where concentrations are usually lower.</p><p>Cleaning up the plastic already in the sea is extremely difficult. Several projects have used large floating barriers to collect plastic from the gyres, but critics argue that this effort would be better spent on stopping plastic from reaching the sea in the first place. Barriers placed in rivers, improved waste collection in coastal cities and reducing the use of single-use plastic are all likely to be more effective. Ultimately, many scientists believe that the problem will only be solved when products are designed so that the plastic in them can be reused or recycled at the end of their lives.</p>',
  groups: [
    { type: 'tfng', from: 1, to: 6, instructions: 'Do the following statements agree with the information given in Reading Passage 1? Choose TRUE, FALSE or NOT GIVEN.', items: [
      {n:1,q:'About half of all plastic ever made was produced in the last two decades.'},
      {n:2,q:'Scientists agree on the exact amount of plastic entering the sea each year.'},
      {n:3,q:'The Great Pacific Garbage Patch can easily be seen from satellites.'},
      {n:4,q:'Fishing nets make up a large part of the Great Pacific Garbage Patch.'},
      {n:5,q:'All countries have banned microbeads in cosmetics.'},
      {n:6,q:'Microplastics have been found in Arctic ice.'}
    ]},
    { type: 'gap', from: 7, to: 13, instructions: 'Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.',
      html: '<p>Plastic waste often reaches the ocean via [[7]]. Lost fishing equipment, known as &ldquo;ghost [[8]]&rdquo;, continues to trap animals. Floating plastic is collected by currents into five [[9]]. Many microplastics come from synthetic [[10]], which release fibres when washed. Some [[11]] have been found with stomachs full of plastic. In the laboratory, microplastics have harmed small creatures such as [[12]]. Many scientists believe products must be [[13]] so that their plastic can be reused or recycled.</p>' }
  ]
},
{
  title: 'Reading Passage 2',
  heading: 'Reviving the Olympic Games',
  text: '<p><b>A</b> The ancient Olympic Games were held at Olympia, in southern Greece, every four years for more than a thousand years, from at least 776 BC until around AD 393. They were a religious festival in honour of the god Zeus as much as a sporting event, and only free Greek men were allowed to compete. Events included running, wrestling, boxing, chariot racing and the pentathlon.</p><p><b>B</b> After the Games ended, the site at Olympia was gradually buried by floods and earthquakes, and for centuries the Games survived only in ancient writings. Interest revived in the eighteenth and nineteenth centuries, when archaeologists began to excavate Olympia, and several countries held local sporting festivals that borrowed the Olympic name. In the English village of Much Wenlock, for example, a doctor named William Penny Brookes organised annual \u201cOlympian Games\u201d from 1850.</p><p><b>C</b> The man most responsible for the modern Games, however, was a French aristocrat, Pierre de Coubertin. Coubertin believed that French schools placed too little emphasis on physical education, and he admired the role of sport in English private schools. He visited Brookes at Much Wenlock in 1890 and became convinced that an international sporting competition could promote both physical health and understanding between nations.</p><p><b>D</b> In 1894, Coubertin organised a conference in Paris at which the International Olympic Committee was founded. It was agreed that the first modern Games would be held in Athens in 1896, in recognition of their Greek origins. Around 240 athletes from 14 countries took part, all of them men. The most celebrated moment was the victory of a Greek water carrier, Spyridon Louis, in the marathon, an event invented for the occasion and inspired by an ancient legend.</p><p><b>E</b> The early modern Games were far from the global event we know today. The 1900 Games in Paris and the 1904 Games in St Louis were spread over several months as part of world fairs, and many competitors did not even realise they were taking part in the Olympics. Women competed for the first time in 1900, though only in a few sports such as tennis and golf.</p><p><b>F</b> Many traditions now associated with the Olympics were added later. The five-ring symbol, designed by Coubertin, first appeared at the 1920 Games in Antwerp, along with the athletes\u2019 oath. The Olympic flame was introduced in 1928, and the torch relay from Olympia to the host city was first held in 1936. The Winter Olympics began in 1924.</p><p><b>G</b> Today, the Games involve more than 10,000 athletes from over 200 nations, and the cost of hosting them has become a major concern. Several cities have withdrawn their bids after public opposition, and the International Olympic Committee has changed its rules to encourage hosts to use existing stadiums rather than building new ones.</p>',
  groups: [
    { type: 'headings', from: 14, to: 19, instructions: 'Reading Passage 2 has seven paragraphs, A\u2013G. Choose the correct heading for paragraphs B\u2013G from the list of headings below.',
      list: ['i  Traditions that came later','ii  A visit that inspired a plan','iii  Early interest in the ancient Games','iv  The rising cost of a global event','v  A slow and confused start','vi  The first modern Games','vii  Why the ancient Games ended','viii  Women take control of the Games'],
      items: [{n:14,q:'Paragraph B'},{n:15,q:'Paragraph C'},{n:16,q:'Paragraph D'},{n:17,q:'Paragraph E'},{n:18,q:'Paragraph F'},{n:19,q:'Paragraph G'}] },
    { type: 'match', from: 20, to: 23, instructions: 'Match each year with the correct event, A\u2013F.',
      box: ['A  the first torch relay','B  the first Winter Olympics','C  the first appearance of the five rings','D  the founding of the International Olympic Committee','E  the first Games in which women competed','F  the first Olympian Games in Much Wenlock'], letters:'ABCDEF',
      items: [{n:20,q:'1850'},{n:21,q:'1894'},{n:22,q:'1920'},{n:23,q:'1936'}] },
    { type: 'gap', from: 24, to: 26, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS from the passage for each answer.',
      html: '<ol class="pe-ol" start="24"><li>The ancient Games honoured the god [[24]].</li><li>Coubertin felt that French schools did not give enough attention to [[25]].</li><li>Spyridon Louis worked as a [[26]].</li></ol>' }
  ]
},
{
  title: 'Reading Passage 3',
  heading: 'Can a machine be creative?',
  text: '<p>When a computer program first defeated the world chess champion in 1997, many commentators were quick to point out what it could not do. Chess, they argued, was a matter of calculation; true creativity, the ability to produce something genuinely new and valuable, would always remain a human preserve. Today, that confidence looks less secure. Artificial intelligence systems can now compose music, write poetry, design buildings and produce paintings that sell at auction. The question of whether machines can be creative is no longer purely theoretical.</p><p>Much depends, of course, on what we mean by creativity. The British researcher Margaret Boden has suggested that there are three kinds. Combinational creativity involves putting familiar ideas together in unfamiliar ways, as in a metaphor or a cartoon. Exploratory creativity involves exploring the possibilities within an existing style or set of rules, as a composer might do within the conventions of jazz. Transformational creativity, the rarest kind, changes the rules themselves, producing ideas that could not have been thought of before. Boden argued that computers were already capable of the first two kinds, and that the third was not impossible in principle.</p><p>Modern AI systems are particularly good at combination and exploration. Trained on millions of examples, they learn the patterns of a style and can generate endless variations on it. A system trained on thousands of landscape paintings can produce a convincing new landscape in seconds. Critics argue, however, that this is imitation rather than creation. The system has no intention, no experience of the world and no idea why one image might be more meaningful than another. It produces what is statistically likely, not what it has chosen to say.</p><p>Supporters reply that human artists also learn by absorbing the work of others, and that originality has always involved recombining what came before. They also point to cases where AI has surprised experts. In 2016, a program playing the board game Go made a move in a match against a world champion that commentators initially thought was a mistake. It turned out to be the key to winning, and professional players have since studied it as an example of a strategy no human had considered.</p><p>My own view is that the debate often confuses two separate questions. The first is whether a machine can produce outputs that people find new and valuable. The answer to this is clearly yes. The second is whether the machine is creative in the way a person is, which involves having something to express and caring about the result. Here the answer, at least for now, seems to be no. A poem produced by a program may move a reader, but the program itself was not moved by anything.</p><p>This distinction matters for practical reasons. If we treat AI systems as creative agents in their own right, we risk overlooking the people whose work they learned from, many of whom have not been asked for permission or paid. It may be more accurate, and fairer, to see these systems as powerful tools that extend human creativity, much as the camera and the synthesiser did before them. The most interesting work is likely to come not from machines alone, but from artists who learn to use them in ways their designers never expected.</p>',
  groups: [
    { type: 'mcq', from: 27, to: 30, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:27, q:'After 1997, many commentators believed that', o:['computers would soon be creative.','chess required creativity.','creativity would remain uniquely human.','AI should not be used in games.']},
      {n:28, q:'According to Boden, transformational creativity', o:['is the most common type.','changes the rules of a style.','is impossible for computers.','involves combining familiar ideas.']},
      {n:29, q:'Critics say that AI systems', o:['produce what is statistically likely.','cannot learn styles.','are too slow to be useful.','copy single works exactly.']},
      {n:30, q:'The Go example is used to show that', o:['AI can make mistakes.','AI can surprise human experts.','humans are better at board games.','commentators are often wrong.']}
    ]},
    { type: 'tfng', yn: true, from: 31, to: 35, instructions: 'Do the following statements agree with the views of the writer in Reading Passage 3? Choose YES, NO or NOT GIVEN.', items: [
      {n:31,q:'Machines can produce work that people find original and valuable.'},
      {n:32,q:'AI systems are creative in the same way as people.'},
      {n:33,q:'People whose work trains AI systems should be considered.'},
      {n:34,q:'AI art will soon be more popular than human art.'},
      {n:35,q:'Artists who use AI in unexpected ways may produce the most interesting work.'}
    ]},
    { type: 'match', from: 36, to: 40, instructions: 'Classify the following as examples of A combinational creativity, B exploratory creativity, or C transformational creativity, according to the passage.',
      box: ['A  combinational creativity','B  exploratory creativity','C  transformational creativity'], letters:'ABC',
      items: [{n:36,q:'a cartoon that links two unrelated ideas'},{n:37,q:'a new piece of jazz that follows its usual conventions'},{n:38,q:'an idea that could not have been thought of before'},{n:39,q:'a new landscape painting in a familiar style'},{n:40,q:'a metaphor'}] }
  ]
}
],
answers: {1:'TRUE',2:'FALSE',3:'FALSE',4:'TRUE',5:'FALSE',6:'TRUE',7:['rivers'],8:['gear'],9:['gyres'],10:['clothing'],11:['seabirds'],12:['plankton'],13:['designed'],
14:'iii',15:'ii',16:'vi',17:'v',18:'i',19:'iv',20:'F',21:'D',22:'C',23:'A',24:['zeus'],25:['physical education'],26:['water carrier'],
27:'C',28:'B',29:'A',30:'B',31:'YES',32:'NO',33:'YES',34:'NOT GIVEN',35:'YES',36:'A',37:'B',38:'C',39:'B',40:'A'}
},

readingG: { passages: [
{
  title: 'Section 1',
  heading: 'Flats to rent &amp; Grocery delivery',
  text: '<h4>Flats to rent in Eastfield</h4><p><b>A</b> One-bedroom flat above a shop on the high street. Furnished. Close to the station. \u00a3850 a month. Available now.</p><p><b>B</b> Two-bedroom ground-floor flat with a private garden. Unfurnished. Pets considered. \u00a31,100 a month.</p><p><b>C</b> Studio flat in a new building with a gym and concierge. All bills included. \u00a3900 a month. Minimum contract of 12 months.</p><p><b>D</b> Two-bedroom flat on the fourth floor, no lift. Recently decorated. Parking space included. \u00a3950 a month.</p><p><b>E</b> Room in a shared house with three students. Shared kitchen and bathroom. \u00a3500 a month. Suitable for a non-smoker.</p><h4>FreshBox grocery delivery</h4><p>Order online or through our app and get your shopping delivered to your door. Delivery is free on orders over \u00a340; smaller orders cost \u00a33.50. Choose a one-hour delivery slot between 7 a.m. and 10 p.m. If an item is out of stock, we will replace it with a similar product unless you tell us not to. You can refuse any replacement at the door and you will not be charged. Frozen and chilled items are delivered in insulated bags. Orders can be changed until 11 p.m. the night before delivery.</p>',
  groups: [
    { type: 'match', from: 1, to: 7, instructions: 'Look at the five flats, A\u2013E. Which flat is described by each statement below? You may use any letter more than once.', box: ['A','B','C','D','E'], letters:'ABCDE',
      items: [{n:1,q:'You can move in immediately.'},{n:2,q:'You will not receive any separate bills.'},{n:3,q:'You might be allowed to keep an animal.'},{n:4,q:'It would be difficult for someone who cannot climb stairs.'},{n:5,q:'You will share some rooms with other people.'},{n:6,q:'It comes with somewhere to leave a car.'},{n:7,q:'You must agree to rent it for at least a year.'}] },
    { type: 'tfng', from: 8, to: 14, instructions: 'Do the following statements agree with the information about FreshBox? Choose TRUE, FALSE or NOT GIVEN.', items: [
      {n:8,q:'You can only order using the app.'},
      {n:9,q:'Delivery costs nothing if you spend more than \u00a340.'},
      {n:10,q:'Deliveries are available before 8 a.m.'},
      {n:11,q:'Missing items are always replaced.'},
      {n:12,q:'You do not pay for replacements you refuse.'},
      {n:13,q:'FreshBox prices are lower than supermarket prices.'},
      {n:14,q:'You can change your order on the morning of delivery.'}
    ]}
  ]
},
{
  title: 'Section 2',
  heading: 'Annual leave &amp; Fire safety',
  text: '<h4>Annual leave</h4><p>Full-time staff are entitled to 25 days of annual leave a year, plus public holidays. Part-time staff receive a proportional amount. Leave requests should be submitted through the HR portal and approved by your line manager before you book any travel. Requests for more than ten consecutive working days need approval from your department head as well. Up to five unused days can be carried over to the next year, but they must be taken by the end of March. If you are ill while on leave, you can take those days again later, provided you send a doctor\u2019s note.</p><h4>Fire safety procedures</h4><p>If you discover a fire, set off the nearest fire alarm by breaking the glass, then leave the building by the nearest safe exit. Do not use the lifts. Do not stop to collect personal belongings. Fire marshals, who wear yellow jackets, will check that each floor is empty. Go to the assembly point in the car park opposite the main entrance and report to your marshal so that you can be counted. Do not return to the building until the fire service tells you it is safe. The fire alarm is tested every Wednesday at 9 a.m.; there is no need to leave the building during this test.</p>',
  groups: [
    { type: 'gap', from: 15, to: 21, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.',
      html: '<ol class="pe-ol" start="15"><li>Full-time staff receive [[15]] of annual leave, plus public holidays.</li><li>Leave requests are submitted using the [[16]].</li><li>Staff should not book [[17]] until their leave has been approved.</li><li>Leave of more than ten working days also needs approval from the [[18]].</li><li>A maximum of [[19]] can be carried over.</li><li>Days carried over must be used by the end of [[20]].</li><li>To take sick days again, you must send a [[21]].</li></ol>' },
    { type: 'gap', from: 22, to: 27, instructions: 'Complete the notes below. Choose ONE WORD ONLY from the text for each answer.',
      html: '<h4>In case of fire</h4><ul><li>Break the [[22]] to set off the alarm</li><li>Never use the [[23]]</li><li>Leave your personal [[24]] behind</li><li>Fire marshals wear yellow [[25]]</li><li>Assembly point: the car [[26]] opposite the main entrance</li><li>Weekly alarm test: every [[27]] at 9 a.m.</li></ul>' }
  ]
},
{
  title: 'Section 3',
  heading: 'How Britain fell in love with tea',
  text: '<p><b>A</b> It is hard to imagine Britain without tea, yet the drink has been part of British life for less than four hundred years. Tea had been drunk in China for thousands of years before Europeans encountered it, and it reached Europe through Dutch and Portuguese traders in the early seventeenth century. The first advertisement for tea in England appeared in a London newspaper in 1658, describing it as a \u201cChina drink, approved by all physicians\u201d.</p><p><b>B</b> Tea\u2019s popularity grew after 1662, when King Charles II married a Portuguese princess, Catherine of Braganza, who was already a keen tea drinker. Her habit made tea fashionable among the wealthy, but for many years it remained a luxury. It was heavily taxed, and in the eighteenth century a pound of tea could cost more than a labourer earned in a week.</p><p><b>C</b> High taxes created a flourishing illegal trade. By the 1770s, it is thought that more tea was smuggled into Britain than was imported legally. Some smuggled tea was mixed with leaves from other plants, or even with sheep dung, to increase its weight. In 1784, the government cut the tax on tea dramatically, and smuggling almost disappeared within a few years.</p><p><b>D</b> As prices fell, tea became a drink for everyone. Factory workers drank it to stay alert during long shifts, and it was often safer than water, because the water had to be boiled. Sugar, which was also becoming cheaper, was added to make tea a source of quick energy.</p><p><b>E</b> Until the nineteenth century, almost all tea came from China, which controlled the trade closely. To reduce this dependence, the British began growing tea in India, first in Assam in the 1830s and later in Darjeeling and Ceylon, now Sri Lanka. By the end of the century, tea from these regions had largely replaced Chinese tea in British cups, and the stronger taste of Assam tea influenced the British preference for tea with milk.</p><p><b>F</b> In the twentieth century, the tea bag transformed the way tea was made. Tea bags were first sold in the United States in the early 1900s, but British drinkers were slow to accept them, and in 1968 only around 3 per cent of tea sold in Britain was in bags. Today the figure is over 95 per cent. Although coffee has become increasingly popular, Britons still drink around 100 million cups of tea a day.</p>',
  groups: [
    { type: 'headings', from: 28, to: 33, instructions: 'The text has six paragraphs, A\u2013F. Choose the correct heading for each paragraph from the list of headings below.',
      list: ['i  A change in how tea is prepared','ii  A royal influence','iii  New sources of supply','iv  An illegal business','v  A drink for working people','vi  Arrival from the East','vii  Tea and good health'],
      items: [{n:28,q:'Paragraph A'},{n:29,q:'Paragraph B'},{n:30,q:'Paragraph C'},{n:31,q:'Paragraph D'},{n:32,q:'Paragraph E'},{n:33,q:'Paragraph F'}] },
    { type: 'mcq', from: 34, to: 37, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:34, q:'The 1658 advertisement described tea as', o:['a cheap drink.','recommended by doctors.','popular in Portugal.','grown in England.']},
      {n:35, q:'Why did smuggling decline after 1784?', o:['Smugglers were punished more severely.','The tax on tea was reduced.','Tea from India became available.','People started drinking coffee.']},
      {n:36, q:'Factory workers drank tea partly because', o:['it was safer than water.','their employers provided it free.','it helped them sleep.','it was cheaper than milk.']},
      {n:37, q:'In 1968, tea bags', o:['were not yet sold in Britain.','made up a small share of sales.','were more popular than loose tea.','were banned in some shops.']}
    ]},
    { type: 'gap', from: 38, to: 40, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS from the text for each answer.',
      html: '<ol class="pe-ol" start="38"><li>Tea first reached Europe through Dutch and [[38]] traders.</li><li>The British first grew tea in India in [[39]].</li><li>The strong taste of Assam tea helped create the British habit of adding [[40]].</li></ol>' }
  ]
}
],
answers: {1:'A',2:'C',3:'B',4:'D',5:'E',6:'D',7:'C',8:'FALSE',9:'TRUE',10:'TRUE',11:'FALSE',12:'TRUE',13:'NOT GIVEN',14:'FALSE',
15:['25 days','twenty-five days'],16:['hr portal'],17:['travel'],18:['department head'],19:['five days','5 days','five unused days'],20:['march'],21:['doctor\u2019s note','doctors note',"doctor's note"],22:['glass'],23:['lifts'],24:['belongings'],25:['jackets'],26:['park'],27:['wednesday'],
28:'vi',29:'ii',30:'iv',31:'v',32:'iii',33:'i',34:'B',35:'B',36:'A',37:'B',38:['portuguese'],39:['assam'],40:['milk']}
},

writing: {
  academic: {
    t1: { prompt: 'The chart below shows the percentage of electricity produced from renewable sources in four countries in 2000 and 2020.<br><br>Summarise the information by selecting and reporting the main features, and make comparisons where relevant.<br><br>Write at least 150 words.',
      chart: { title: 'Electricity from renewable sources (%)', years: ['2000','2020'], series: [['Germany',[6,45]],['UK',[3,43]],['India',[16,22]],['USA',[9,20]]] } },
    t2: { prompt: 'Some people think that all advertising aimed at children should be banned.<br><br>To what extent do you agree or disagree?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  },
  gt: {
    t1: { prompt: 'Your luggage did not arrive at the end of a recent flight.<br><br>Write a letter to the airline. In your letter<ul><li>give details of your flight and luggage</li><li>explain the problems this has caused you</li><li>say what you would like the airline to do</li></ul>Write at least 150 words. You do NOT need to write any addresses.<br><br>Begin your letter as follows: <i>Dear Sir or Madam,</i>' },
    t2: { prompt: 'Some people prefer to work for a large company, while others prefer to work for a small one.<br><br>Discuss the advantages of both and give your own opinion.<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  }
},

speaking: {
  part1: [
    'Let\u2019s talk about shopping. Do you enjoy going shopping?',
    'Do you prefer shopping online or in shops? Why?',
    'Now let\u2019s talk about weekends. What do you usually do at the weekend?',
    'Is there anything you would like to do at weekends but don\u2019t have time for?',
    'Do you prefer busy weekends or relaxing ones?'
  ],
  topic: 'books and films',
  part2: { card: 'Describe a book or a film that made you think about something in a new way.', points: ['what it was','when you read or watched it','what it was about'], last: 'and explain how it changed the way you think.' },
  part3: [
    'Do you think people read fewer books than in the past?',
    'Why are films based on true stories so popular?',
    'Should children be encouraged to read rather than watch films?',
    'How might technology change the way people read in the future?'
  ]
}
};
