/* PrepEve IELTS Mock Test 2 - original content written by PrepEve in the format of the real IELTS test. */
window.PE_TEST = {
id: 2,
title: 'PrepEve IELTS Mock Test 2',
audio: '/assets/mock/audio/t2/',

/* ============================ LISTENING ============================ */
listening: { parts: [
{
  title: 'Part 1',
  intro: 'You will hear a woman phoning a holiday cottage company to ask about a booking. First, you have some time to look at questions 1 to 10.',
  groups: [{
    type: 'gap', from: 1, to: 10,
    instructions: 'Complete the notes below. Write ONE WORD AND/OR A NUMBER for each answer.',
    html: '<h4>Seaview Holiday Cottages &ndash; enquiry</h4><table class="pe-form"><tr><td>Caller&rsquo;s name:</td><td>Emma [[1]]</td></tr><tr><td>Number of guests:</td><td>[[2]] adults and two children</td></tr><tr><td>Arrival date:</td><td>[[3]] July</td></tr><tr><td>Length of stay:</td><td>[[4]] nights</td></tr><tr><td>Cottage chosen:</td><td>The [[5]] Cottage</td></tr><tr><td>Price per night:</td><td>&pound;[[6]]</td></tr><tr><td>Deposit:</td><td>[[7]] per cent of total cost</td></tr><tr><td>Extra item requested:</td><td>a [[8]] for the baby</td></tr><tr><td>Keys collected from:</td><td>the [[9]] next door</td></tr><tr><td>Pets:</td><td>not allowed, except [[10]] dogs</td></tr></table>'
  }],
  answers: {1:['harrington'],2:['3','three'],3:['22','22nd','twenty-second'],4:['5','five'],5:['harbour','harbor'],6:['120','120.00'],7:['20','twenty'],8:['cot'],9:['bakery'],10:['guide']},
  script: [
    ['M','Seaview Holiday Cottages, good afternoon. This is Tom speaking.'],
    ['F','Hello. I\u2019d like to ask about renting a cottage in July.'],
    ['M','Certainly. Could I have your name first?'],
    ['F','Yes, it\u2019s Emma Harrington. That\u2019s H, A, double R, I, N, G, T, O, N.'],
    ['M','Thank you, Ms Harrington. And how many people would be staying?'],
    ['F','There are four of us adults, actually no, sorry, my brother can\u2019t come now, so three adults, and two children.'],
    ['M','Three adults and two children. And when would you like to arrive?'],
    ['F','We were thinking of the 18th, but my husband can\u2019t get time off until the following week, so let\u2019s say Saturday the 22nd of July.'],
    ['M','The 22nd. And for how long?'],
    ['F','A week would be lovely, but it\u2019s a bit expensive, so five nights.'],
    ['M','Five nights, fine. Now, for a group your size, I can offer Rose Cottage or Harbour Cottage. Rose Cottage is in the village, and it has a lovely garden, but the third bedroom is very small. Harbour Cottage is right on the seafront and all the bedrooms are a good size.'],
    ['F','The children would love to be near the sea. We\u2019ll take Harbour Cottage.'],
    ['M','Good choice. In July it\u2019s 135 pounds a night, but we\u2019re offering a discount for bookings made this month, so it would be 120 pounds a night.'],
    ['F','That\u2019s great. How much do I need to pay now?'],
    ['M','We ask for a deposit of 20 per cent of the total, and the rest is due four weeks before you arrive.'],
    ['F','OK. One more thing: our youngest is only one. Is there anything for babies?'],
    ['M','We can provide a high chair and a cot. Would you like both?'],
    ['F','We\u2019ll bring our own high chair, so just the cot, please.'],
    ['M','No problem. When you arrive, you can pick up the keys from the bakery next door. The caf\u00e9 opposite closes early, so please don\u2019t go there.'],
    ['F','The bakery. And can we bring our dog?'],
    ['M','I\u2019m sorry, we don\u2019t allow pets in Harbour Cottage. The only exception is guide dogs.'],
    ['F','Never mind. My mother will look after him. Thank you very much.']
  ]
},
{
  title: 'Part 2',
  intro: 'You will hear a guide giving a talk to new members of the Westbrook Public Library. First, you have some time to look at questions 11 to 20.',
  groups: [
    { type: 'mcq', from: 11, to: 15, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:11, q:'The library building was originally', o:['a railway station.','a theatre.','a bank.']},
      {n:12, q:'How long can new members borrow books for?', o:['one week','two weeks','three weeks']},
      {n:13, q:'Members can renew books', o:['only in person.','up to three times.','online or by phone.']},
      {n:14, q:'What is free for members?', o:['printing','using the computers','reserving books']},
      {n:15, q:'The library is planning to', o:['open on Sundays.','start a film club.','build a caf\u00e9.']}
    ]},
    { type: 'match', from: 16, to: 20, instructions: 'Which floor of the library is each facility on? Choose FIVE answers from the box and write the correct letter, A\u2013D, next to questions 16\u201320. You may use any letter more than once.',
      box: ['A  basement','B  ground floor','C  first floor','D  second floor'], letters:'ABCD',
      items: [{n:16,q:'children\u2019s section'},{n:17,q:'quiet study room'},{n:18,q:'local history archive'},{n:19,q:'newspapers and magazines'},{n:20,q:'meeting rooms'}] }
  ],
  answers: {11:'C',12:'C',13:'C',14:'B',15:'B',16:'B',17:'D',18:'A',19:'B',20:'C'},
  script: [
    ['M','Welcome, everyone, and thank you for joining Westbrook Library. My name is Daniel, and I\u2019ll give you a quick introduction before you explore the building.'],
    ['M','Many visitors assume this building was once a theatre, because of the grand staircase, and others think it was the old railway station, which was actually across the road. In fact, it was built in 1890 as a bank, and you can still see the old safe in the basement.'],
    ['M','Now, borrowing. Many libraries give you two weeks, but here new members can keep books for three weeks. If you need longer, you can renew them. You don\u2019t need to come in; you can do it online or by phone, and there\u2019s no limit on how many times, unless someone else has reserved the book.'],
    ['M','Reserving a book costs fifty pence, and printing is ten pence a page, I\u2019m afraid. But the computers themselves are completely free for members to use, for up to two hours a day.'],
    ['M','We\u2019re always looking for ways to improve. We did ask the council about Sunday opening, but there isn\u2019t the money for that yet, and there\u2019s simply no space for a caf\u00e9. What we will be launching in the autumn is a monthly film club, showing classic films on the big screen in the hall.'],
    ['M','Finally, let me tell you where everything is. The basement holds the local history archive, with maps and old photographs of the town. Here on the ground floor, as you can see, are the newspapers and magazines, and through the arch on your left is the children\u2019s section, which is kept here so parents with buggies don\u2019t have to use the stairs. The first floor has the meeting rooms, which local groups can book. And if you need silence, the quiet study room is right at the top, on the second floor.']
  ]
},
{
  title: 'Part 3',
  intro: 'You will hear a student, Hannah, talking to her tutor, Dr Lewis, about a field trip to study a river. First, you have some time to look at questions 21 to 30.',
  groups: [
    { type: 'mcq', from: 21, to: 24, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:21, q:'What was the main purpose of the field trip?', o:['to measure water pollution','to compare plant life along the river','to study how the river changes shape']},
      {n:22, q:'What problem did the students have on the first day?', o:['Some equipment was missing.','The river was too deep.','It rained heavily.']},
      {n:23, q:'The tutor suggests that in their report the students should', o:['include more photographs.','explain their methods in more detail.','shorten the introduction.']},
      {n:24, q:'Hannah thinks the most surprising finding was', o:['the speed of the water.','the amount of erosion.','the number of fish.']}
    ]},
    { type: 'match', from: 25, to: 30, instructions: 'What does the tutor say about each section of the report? Choose SIX answers from the box and write the correct letter, A\u2013G, next to questions 25\u201330.',
      box: ['A  too short','B  well organised','C  needs references','D  contains errors','E  repeats other sections','F  should be moved','G  missing completely'], letters:'ABCDEFG',
      items: [{n:25,q:'Introduction'},{n:26,q:'Literature review'},{n:27,q:'Methods'},{n:28,q:'Results'},{n:29,q:'Discussion'},{n:30,q:'Conclusion'}] }
  ],
  answers: {21:'C',22:'A',23:'B',24:'B',25:'B',26:'C',27:'A',28:'D',29:'E',30:'G'},
  script: [
    ['F','Thanks for seeing us, Dr Lewis. We wanted to talk about our report on the river field trip.'],
    ['M','Of course, Hannah. Remind me, what was the main aim of the trip?'],
    ['F','We did test the water quality a little, and we noted the plants, but really the point was to see how the river changes its shape as it moves downstream.'],
    ['M','Right. And how did the first day go?'],
    ['F','Not well. The weather was actually fine, and the river was shallow enough to walk in, but when we opened the boxes, half the measuring poles weren\u2019t there. We had to borrow some from another group.'],
    ['M','I see. Now, I\u2019ve read your draft. The photographs are good, and the introduction is fine as it is. The main thing I\u2019d ask is that you explain exactly how you took your measurements. Someone should be able to repeat your study.'],
    ['F','OK. We can do that.'],
    ['M','What surprised you most?'],
    ['F','I expected the water to be fast, and it was, but what really surprised me was how much of the bank had been worn away since the last survey. It\u2019s lost nearly two metres in some places.'],
    ['M','That\u2019s an important finding. Let me go through the sections. Your introduction is clear and well organised; I wouldn\u2019t change it. The literature review covers the right ideas, but you haven\u2019t said where they come from, so you need to add references.'],
    ['F','Right.'],
    ['M','The methods section is the weakest. It\u2019s only half a page, which is too short for what you did. The results section has the right information, but I found mistakes in two of the tables, so please check your calculations.'],
    ['F','We\u2019ll check them.'],
    ['M','In the discussion, you mostly say again what you wrote in the results, rather than explaining what it means. And finally, the conclusion. Well, there isn\u2019t one. You need to add it.'],
    ['F','Oh dear, we must have forgotten. Thank you, that\u2019s really helpful.']
  ]
},
{
  title: 'Part 4',
  intro: 'You will hear part of a lecture about how colour is used in marketing. First, you have some time to look at questions 31 to 40.',
  groups: [{
    type: 'gap', from: 31, to: 40,
    instructions: 'Complete the notes below. Write ONE WORD ONLY for each answer.',
    html: '<h4>Colour in marketing</h4><p><b>Why colour matters</b></p><ul><li>shoppers form a first impression of a product in about 90 [[31]]</li><li>colour can increase how easily people recognise a [[32]] by up to 80%</li></ul><p><b>Common associations</b></p><ul><li>blue: used by banks because it suggests [[33]]</li><li>red: creates a sense of [[34]], so it is often used in sales</li><li>green: linked to nature and [[35]]</li></ul><p><b>Problems</b></p><ul><li>meanings of colours vary between [[36]]</li><li>personal [[37]] also affects how people react</li></ul><p><b>Research findings</b></p><ul><li>the &ldquo;fit&rdquo; between a colour and the [[38]] of a product matters most</li><li>using too many colours can cause [[39]]</li><li>companies should test colours with real [[40]] before launching</li></ul>'
  }],
  answers: {31:['seconds'],32:['brand'],33:['trust','reliability'],34:['urgency'],35:['health'],36:['cultures','culture','countries'],37:['experience','experiences'],38:['personality'],39:['confusion'],40:['customers','consumers']},
  script: [
    ['M','In today\u2019s lecture, I want to look at one of the most powerful and most misunderstood tools in marketing: colour.'],
    ['M','Let\u2019s begin with why it matters. Studies suggest that shoppers make their first judgement about a product within about ninety seconds, and that a large part of that judgement is based on colour alone. Colour also helps memory. Research has found that a consistent colour can increase how easily people recognise a brand by as much as eighty per cent. Think of how quickly you can spot certain drinks on a supermarket shelf.'],
    ['M','Some colours have strong associations. Blue is the favourite of banks and insurance companies, because it suggests trust and stability. Red, on the other hand, creates a feeling of urgency, which is why you see it so often on sale signs and in fast-food restaurants. Green is linked to nature, and increasingly to health, so it\u2019s popular with food and wellness brands.'],
    ['M','However, we need to be careful. These meanings are not universal. White, for example, suggests purity in many Western countries but is associated with mourning in parts of Asia. So the meaning of a colour can vary between cultures. And even within one culture, personal experience matters: someone who had a bad experience in a green hospital room may not feel calm when they see that colour.'],
    ['M','So what does the research actually tell us? The most consistent finding is that what matters is not the colour itself, but how well it fits the personality of the product. A rugged outdoor brand in pale pink may feel wrong to customers. Secondly, more is not better. Brands that use too many colours tend to cause confusion, and customers struggle to remember them. And finally, intuition is not enough. Before launching a product, companies should test their colours with real customers, because what designers like is not always what buyers respond to.']
  ]
}
]},

/* ============================ READING: ACADEMIC ============================ */
readingA: { passages: [
{
  title: 'Reading Passage 1',
  heading: 'The hidden network beneath the forest',
  text: '<p>Walk through any old forest and you are walking on top of one of the most complex communication systems in nature. Beneath the soil, the roots of most trees are connected to fine threads of fungi. These threads, called hyphae, are far thinner than a human hair, but together they can stretch for hundreds of kilometres in a single handful of soil.</p><p>The relationship between trees and fungi is an ancient partnership. The fungi cannot produce their own food, so they take sugars that the trees make from sunlight. In return, the fungi collect water and minerals such as phosphorus and nitrogen from the soil and pass them to the tree roots. Scientists estimate that around 90 per cent of land plants depend on this kind of arrangement.</p><p>In the 1990s, the Canadian ecologist Suzanne Simard showed that the network does more than link one tree to one fungus. Using carbon that could be traced, her team found that sugars moved from one tree to another through the fungal threads. In some cases, large, older trees appeared to send carbon to young seedlings growing in deep shade, where they could not make enough food for themselves. Simard called the largest and most connected trees \u201cmother trees\u201d.</p><p>The idea caught the public imagination. Newspapers began to describe a \u201cwood wide web\u201d through which trees shared food and even warned each other about insect attacks. Several popular books suggested that forests behave almost like families, with parents caring for their young.</p><p>More recently, however, some scientists have argued that these claims have gone beyond the evidence. A review published in 2023 examined dozens of field studies and concluded that, while fungal networks clearly exist, there is little proof that trees deliberately help their relatives through them. In many experiments, it was not possible to rule out other explanations, such as carbon moving through the soil itself. The authors did not say that the earlier research was wrong, but that the popular story had become simpler and more certain than the science.</p><p>Despite the debate, there is agreement on one practical point. Fungal networks take many years to form and are easily damaged when forests are cleared or heavy machinery compacts the soil. Foresters in some regions now leave older trees standing when they cut a forest, in the hope that the network around them will help a new generation of trees to grow.</p>',
  groups: [
    { type: 'tfng', from: 1, to: 7, instructions: 'Do the following statements agree with the information given in Reading Passage 1? Choose TRUE, FALSE or NOT GIVEN.', items: [
      {n:1,q:'Fungal threads in a small amount of soil can be extremely long in total.'},
      {n:2,q:'Fungi make sugars from sunlight and give them to trees.'},
      {n:3,q:'Most land plants rely on a partnership with fungi.'},
      {n:4,q:'Simard\u2019s research was carried out in a tropical rainforest.'},
      {n:5,q:'Simard found evidence that carbon could move between trees.'},
      {n:6,q:'The 2023 review stated that Simard\u2019s research was incorrect.'},
      {n:7,q:'Heavy machinery can harm fungal networks.'}
    ]},
    { type: 'gap', from: 8, to: 13, instructions: 'Complete the sentences below. Choose ONE WORD ONLY from the passage for each answer.',
      html: '<ol class="pe-ol" start="8"><li>The fine threads of fungi are known as [[8]].</li><li>Fungi supply trees with water and minerals such as [[9]] and nitrogen.</li><li>Older trees seemed to support young seedlings growing in deep [[10]].</li><li>Some writers claimed that trees warned each other about attacks by [[11]].</li><li>Critics say the popular story is simpler and more [[12]] than the science.</li><li>Some foresters now leave [[13]] trees standing when they cut a forest.</li></ol>' }
  ]
},
{
  title: 'Reading Passage 2',
  heading: 'The box that changed the world',
  text: '<p><b>A</b> Almost everything you own has, at some point, travelled inside a steel box. The standard shipping container, 20 or 40 feet long, is so ordinary that it is easy to forget how recent it is. Before the 1950s, cargo was loaded onto ships piece by piece: sacks, barrels and crates were carried up gangways or lifted in nets, and a single ship could take a week or more to unload.</p><p><b>B</b> This system, known as break-bulk shipping, was slow and expensive. Loading and unloading could account for half the cost of a voyage, and goods were frequently damaged or stolen on the docks. Ships often spent more time in port than at sea.</p><p><b>C</b> The man usually credited with changing this was Malcom McLean, an American trucking businessman. In 1956 he converted an old tanker ship, the Ideal X, to carry 58 truck-sized metal boxes from New Jersey to Texas. McLean calculated that loading cargo in containers cost less than 16 cents a ton, compared with nearly six dollars by traditional methods.</p><p><b>D</b> Success was not immediate. Dock workers feared, correctly, that containers would destroy many of their jobs, and there were long strikes in several ports. Different companies also built boxes of different sizes, so a container from one firm could not be lifted by another firm\u2019s cranes. It was only in the late 1960s that international standards for container size and corner fittings were agreed.</p><p><b>E</b> Once standards were in place, growth was rapid. Ports such as Rotterdam and Singapore invested heavily in huge cranes and storage areas, while older city-centre ports that could not expand, including much of London\u2019s docklands, went into decline. Today the largest ships carry more than 24,000 containers.</p><p><b>F</b> Economists still debate how much the container itself changed world trade. Some argue that it was more important than any trade agreement, because it made it cheap to move parts between factories in different countries. Others point out that falling costs were also the result of larger ships, cheaper fuel and better information technology.</p>',
  groups: [
    { type: 'match', from: 14, to: 19, instructions: 'Reading Passage 2 has six paragraphs, A\u2013F. Which paragraph contains the following information? You may use any letter more than once.', letters:'ABCDEF',
      items: [{n:14,q:'a comparison of the cost of two loading methods'},{n:15,q:'the reason why some ports lost business'},{n:16,q:'a description of how cargo was handled before containers'},{n:17,q:'opposition from workers'},{n:18,q:'different views about the importance of containers'},{n:19,q:'a reference to losses through theft'}] },
    { type: 'mcq', from: 20, to: 22, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:20, q:'Under break-bulk shipping, ships', o:['carried less cargo than today.','often stayed in port longer than they spent sailing.','were usually unloaded in one day.','rarely carried valuable goods.']},
      {n:21, q:'What held back the early growth of containers?', o:['a lack of suitable ships','high fuel costs','boxes of different sizes','government rules on trade']},
      {n:22, q:'According to the passage, London\u2019s docklands declined because', o:['dock workers went on strike.','they were too small to expand.','ships became too expensive.','containers were banned there.']}
    ]},
    { type: 'gap', from: 23, to: 26, instructions: 'Complete the summary below. Choose NO MORE THAN TWO WORDS from the passage for each answer.',
      html: '<p>In 1956, Malcom McLean, who worked in the [[23]] business, used a converted [[24]] to carry 58 containers. Growth of the system was slow until the late 1960s, when international standards for size and [[25]] were agreed. Some economists believe the container was more important than any [[26]].</p>' }
  ]
},
{
  title: 'Reading Passage 3',
  heading: 'Why we put things off',
  text: '<p>Almost everyone procrastinates sometimes, but for about one in five adults, putting things off is a constant problem that damages their health, their finances and their careers. For a long time, procrastination was treated as a simple matter of poor time management or laziness. People were told to use better diaries, make lists and try harder. Researchers now believe this view is largely mistaken.</p><p>According to the psychologist Tim Pychyl, procrastination is mainly a problem of managing emotions, not time. When a task makes us feel bored, anxious or insecure, avoiding it brings immediate relief. Checking a phone or tidying a desk makes us feel better for a moment, and this short-term reward is exactly what makes the habit so hard to break. In other words, we are not avoiding the task; we are avoiding the feeling the task produces.</p><p>This explains why procrastinators are often not lazy at all. Many work extremely hard on less important jobs while the important one waits. It also explains why simply telling people to plan better rarely helps. A perfect timetable does nothing about the anxiety that a difficult report creates.</p><p>Another factor is how we think about our future selves. Brain-scan studies have found that when people think about themselves in ten years\u2019 time, the pattern of activity looks more like thinking about a stranger than about themselves. It is therefore easy to hand an unpleasant job to that \u201cstranger\u201d. In one experiment, people who were shown digitally aged pictures of their own faces later chose to save more money for retirement, suggesting that feeling closer to our future selves may change behaviour.</p><p>What, then, can be done? I believe the most useful advice is also the simplest: make starting easier. Many people find that once they begin a task, it is less unpleasant than they expected, so promising to work on something for just ten minutes can break the cycle. It also helps to forgive yourself. A study of university students found that those who forgave themselves for procrastinating before one exam procrastinated less before the next. Feeling guilty, it seems, only adds another negative emotion to avoid.</p><p>None of this means that deadlines and lists are useless. But they work best when they are combined with an honest look at the feelings behind the delay. Procrastination is not a character flaw to be punished; it is a habit, and habits can be changed.</p>',
  groups: [
    { type: 'mcq', from: 27, to: 30, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:27, q:'In the past, procrastination was mainly seen as', o:['a medical condition.','a problem of organisation or effort.','a result of stress at work.','an emotional difficulty.']},
      {n:28, q:'According to Pychyl, people delay tasks in order to', o:['save time for more important work.','avoid unpleasant feelings.','wait for more information.','get help from others.']},
      {n:29, q:'The writer mentions procrastinators working on less important jobs to show that', o:['they are not necessarily lazy.','they choose easy tasks first.','they prefer working alone.','they manage time well.']},
      {n:30, q:'The experiment with aged photographs suggests that', o:['people dislike seeing themselves older.','people save more when they feel connected to their future selves.','older people save more money.','brain scans can predict behaviour.']}
    ]},
    { type: 'tfng', yn: true, from: 31, to: 35, instructions: 'Do the following statements agree with the claims of the writer in Reading Passage 3? Choose YES, NO or NOT GIVEN.', items: [
      {n:31,q:'Better planning alone usually solves procrastination.'},
      {n:32,q:'Committing to a short period of work is helpful advice.'},
      {n:33,q:'Students who forgive themselves are more likely to pass exams.'},
      {n:34,q:'Feeling guilty about delay makes the problem worse.'},
      {n:35,q:'Deadlines have no value for people who procrastinate.'}
    ]},
    { type: 'match', from: 36, to: 40, instructions: 'Complete the summary using the list of words, A\u2013H, below.',
      box: ['A  relief','B  strangers','C  timetable','D  emotions','E  forgiveness','F  family','G  habit','H  punishment'], letters:'ABCDEFGH',
      items: [
        {n:36,q:'Researchers now see procrastination as a problem of managing ____.'},
        {n:37,q:'Avoiding a task gives a feeling of immediate ____.'},
        {n:38,q:'People may think of their future selves almost as ____.'},
        {n:39,q:'Showing ____ towards yourself can reduce future delay.'},
        {n:40,q:'The writer describes procrastination as a ____ that can be changed.'}
      ] }
  ]
}
],
answers: {1:'TRUE',2:'FALSE',3:'TRUE',4:'NOT GIVEN',5:'TRUE',6:'FALSE',7:'TRUE',8:['hyphae'],9:['phosphorus'],10:['shade'],11:['insects','insect'],12:['certain'],13:['older','old'],
14:'C',15:'E',16:'A',17:'D',18:'F',19:'B',20:'B',21:'C',22:'B',23:['trucking'],24:['tanker','tanker ship'],25:['corner fittings'],26:['trade agreement'],
27:'B',28:'B',29:'A',30:'B',31:'NO',32:'YES',33:'NOT GIVEN',34:'YES',35:'NO',36:'D',37:'A',38:'B',39:'E',40:'G'}
},

/* ============================ READING: GENERAL TRAINING ============================ */
readingG: { passages: [
{
  title: 'Section 1',
  heading: 'Language courses &amp; City Bus Pass',
  text: '<h4>Evening language courses at Northgate College</h4><p><b>A  Spanish for Travellers</b> Eight weeks, Tuesday evenings. Learn the phrases you need for hotels, restaurants and transport. No homework. \u00a390.</p><p><b>B  French Conversation</b> Ten weeks, Monday evenings. For learners who already know some French. Small groups of no more than eight. \u00a3120.</p><p><b>C  Beginners\u2019 Japanese</b> Twelve weeks, Wednesday evenings. Covers speaking and the two basic writing systems. Course book included in the price. \u00a3150.</p><p><b>D  Business English</b> Ten weeks, Thursday evenings. Emails, meetings and presentations. Leads to an official certificate. Employers may pay the fee. \u00a3160.</p><p><b>E  Italian Online</b> Eight weeks, study at any time using video lessons, plus one live online class a week. \u00a375.</p><h4>City Bus Pass: important changes</h4><p>From 1 March, paper bus passes will no longer be sold. Passengers can instead use a smart card or the City Travel app. Smart cards cost \u00a33, which will be refunded if the card is returned in good condition. Monthly passes will be 5% cheaper on the app than on a smart card. Passengers aged over 65 will continue to travel free but must apply for a new card by 30 April. Students in full-time education can get a 30% discount with a valid student card. Passes bought before 1 March can still be used until they expire.</p>',
  groups: [
    { type: 'match', from: 1, to: 7, instructions: 'Look at the five language courses, A\u2013E. Which course is described by each statement below? You may use any letter more than once.', box: ['A  Spanish for Travellers','B  French Conversation','C  Beginners\u2019 Japanese','D  Business English','E  Italian Online'], letters:'ABCDE',
      items: [{n:1,q:'It is not suitable for complete beginners.'},{n:2,q:'You can study when it suits you.'},{n:3,q:'The price includes a book.'},{n:4,q:'Your company might pay for it.'},{n:5,q:'It is the cheapest course.'},{n:6,q:'There is no work to do at home.'},{n:7,q:'It is the longest course.'}] },
    { type: 'tfng', from: 8, to: 14, instructions: 'Do the following statements agree with the information about the City Bus Pass? Choose TRUE, FALSE or NOT GIVEN.', items: [
      {n:8,q:'Paper bus passes will stop being sold from 1 March.'},
      {n:9,q:'The \u00a33 for a smart card cannot be returned.'},
      {n:10,q:'Monthly passes cost less on the app than on a smart card.'},
      {n:11,q:'People over 65 will have to start paying for bus travel.'},
      {n:12,q:'Part-time students can get a discount.'},
      {n:13,q:'Old paper passes become invalid on 1 March.'},
      {n:14,q:'The City Travel app can be used to plan journeys.'}
    ]}
  ]
},
{
  title: 'Section 2',
  heading: 'Staff parking &amp; First aid at work',
  text: '<h4>Applying for a staff parking permit</h4><p>Parking at the main office is limited, so permits are given only to staff who meet at least one of these conditions: they live more than 10 kilometres from the office, they have a disability, or their work requires them to drive during the day. Apply using the form on the staff website, and attach a copy of your driving licence. Permits are issued for 12 months and cost \u00a35 a month, taken directly from your salary. If you are going to be absent for more than four weeks, you can suspend your permit and stop paying. Staff who share a car with at least two colleagues are given priority spaces near the entrance. Permits must be displayed on the windscreen at all times; cars without a permit will be clamped.</p><h4>First aid at work</h4><p>Every floor of the building has at least two trained first aiders, whose names and photos are shown on the noticeboard by the lifts. First-aid kits are kept in the kitchen on each floor. If you use anything from a kit, tell the office manager so that it can be replaced. In an emergency, call 999 first and then inform reception, who will direct the ambulance team. The defibrillator is in the main reception area and can be used by anyone; it gives spoken instructions. All accidents must be reported on the online accident form within 24 hours.</p>',
  groups: [
    { type: 'gap', from: 15, to: 21, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.',
      html: '<ol class="pe-ol" start="15"><li>Staff who live over [[15]] from the office can apply for a permit.</li><li>A copy of your [[16]] must be attached to the application.</li><li>Permits last for [[17]].</li><li>The cost is taken from your [[18]].</li><li>You can [[19]] your permit if you will be away for over four weeks.</li><li>People who share cars get [[20]] near the entrance.</li><li>Cars without a permit will be [[21]].</li></ol>' },
    { type: 'gap', from: 22, to: 27, instructions: 'Complete the notes below. Choose ONE WORD ONLY from the text for each answer.',
      html: '<h4>First aid</h4><ul><li>First aiders&rsquo; photos: on the noticeboard by the [[22]]</li><li>First-aid kits: in the [[23]] on every floor</li><li>Used items: tell the office [[24]]</li><li>Emergency: call 999, then tell [[25]]</li><li>Defibrillator: gives spoken [[26]]</li><li>Accidents: report within 24 [[27]]</li></ul>' }
  ]
},
{
  title: 'Section 3',
  heading: 'Cities on two wheels',
  text: '<p><b>A</b> In the 1890s, the bicycle was the height of fashion. In cities across Europe and North America, cycling clubs organised races, and newspapers published maps of the best routes. For many women in particular, the bicycle brought a new kind of freedom, allowing them to travel without a chaperone and encouraging more practical styles of clothing.</p><p><b>B</b> By the 1950s, however, the car had pushed the bicycle to the edges of city life. Planners widened roads, built car parks in city centres and removed tram lines. In many places, cycling came to be seen as something only children or people who could not afford a car would do.</p><p><b>C</b> The change began in the Netherlands in the 1970s. Rising numbers of road deaths, including many children, led to public protests under the slogan \u201cStop the child murder\u201d. At the same time, the oil crisis of 1973 made fuel expensive and showed how dependent the country was on imported oil. Dutch governments responded by building separate cycle paths and calming traffic in residential streets.</p><p><b>D</b> Other cities followed more slowly. Copenhagen built a network of cycle lanes separated from traffic by a kerb, and Paris introduced one of the first large public bike-sharing schemes in 2007, with thousands of bicycles that could be hired for short trips. More recently, electric bicycles have made longer journeys and hilly routes possible for people who would not otherwise cycle.</p><p><b>E</b> Yet cycling remains a minority choice in most cities. Surveys show that the main reason people give for not cycling is fear of traffic, not distance or bad weather. Researchers have found that painting a line on a busy road does little to change this; what makes a real difference is physical separation between bikes and cars.</p><p><b>F</b> Supporters argue that the benefits go well beyond transport. Studies link regular cycling to lower rates of heart disease, and shops on streets with cycle lanes often report that their customers visit more frequently, even if they spend less on each visit. The challenge for city leaders is to convince residents that space taken from cars will bring these benefits.</p>',
  groups: [
    { type: 'headings', from: 28, to: 33, instructions: 'The text has six paragraphs, A\u2013F. Choose the correct heading for each paragraph from the list of headings below.',
      list: ['i  Wider gains for health and business','ii  A golden age for a new machine','iii  The main barrier to more cycling','iv  Losing ground to the motor car','v  How the price of bicycles fell','vi  New ideas spread to other cities','vii  A national turning point'],
      items: [{n:28,q:'Paragraph A'},{n:29,q:'Paragraph B'},{n:30,q:'Paragraph C'},{n:31,q:'Paragraph D'},{n:32,q:'Paragraph E'},{n:33,q:'Paragraph F'}] },
    { type: 'mcq', from: 34, to: 37, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:34, q:'In the 1890s, the bicycle gave many women', o:['a way to earn money.','more independence.','a place in racing clubs.','cheaper clothing.']},
      {n:35, q:'What led to change in the Netherlands in the 1970s?', o:['traffic deaths and an oil crisis','new laws and cheaper bicycles','bike-sharing and electric bikes','road widening and tram closures']},
      {n:36, q:'According to surveys, people mainly avoid cycling because of', o:['long distances.','bad weather.','fear of traffic.','the cost of bicycles.']},
      {n:37, q:'Shops on streets with cycle lanes report that customers', o:['spend more on each visit.','come more often.','arrive mainly by car.','prefer to shop online.']}
    ]},
    { type: 'gap', from: 38, to: 40, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS from the text for each answer.',
      html: '<ol class="pe-ol" start="38"><li>In the 1950s, many cities removed their [[38]].</li><li>Copenhagen\u2019s cycle lanes are separated from traffic by a [[39]].</li><li>Painting a [[40]] on a busy road does little to make people feel safe.</li></ol>' }
  ]
}
],
answers: {1:'B',2:'E',3:'C',4:'D',5:'E',6:'A',7:'C',8:'TRUE',9:'FALSE',10:'TRUE',11:'FALSE',12:'FALSE',13:'FALSE',14:'NOT GIVEN',
15:['10 kilometres','ten kilometres','10 km'],16:['driving licence','licence','driving license'],17:['12 months','twelve months'],18:['salary'],19:['suspend'],20:['priority spaces'],21:['clamped'],22:['lifts'],23:['kitchen'],24:['manager'],25:['reception'],26:['instructions'],27:['hours'],
28:'ii',29:'iv',30:'vii',31:'vi',32:'iii',33:'i',34:'B',35:'A',36:'C',37:'B',38:['tram lines'],39:['kerb','curb'],40:['line']}
},

/* ============================ WRITING ============================ */
writing: {
  academic: {
    t1: { prompt: 'The table below shows the average number of hours per week that people in one country spent on five leisure activities in 2005 and 2025.<br><br>Summarise the information by selecting and reporting the main features, and make comparisons where relevant.<br><br>Write at least 150 words.<br><br><table class="pe-form"><tr><td><b>Activity</b></td><td><b>2005</b></td><td><b>2025</b></td></tr><tr><td>Watching TV</td><td>18</td><td>9</td></tr><tr><td>Using social media</td><td>2</td><td>14</td></tr><tr><td>Playing sport</td><td>4</td><td>3</td></tr><tr><td>Reading</td><td>6</td><td>4</td></tr><tr><td>Meeting friends</td><td>8</td><td>6</td></tr></table>' },
    t2: { prompt: 'Some people think that governments should spend money on improving public transport rather than building new roads.<br><br>To what extent do you agree or disagree?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  },
  gt: {
    t1: { prompt: 'There is a problem with the flat you are renting.<br><br>Write a letter to your landlord. In your letter<ul><li>describe the problem</li><li>explain how it is affecting you</li><li>say what you would like the landlord to do</li></ul>Write at least 150 words. You do NOT need to write any addresses.<br><br>Begin your letter as follows: <i>Dear ...,</i>' },
    t2: { prompt: 'Children today spend much more time looking at screens than in the past.<br><br>What are the reasons for this? What can be done to reduce it?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  }
},

/* ============================ SPEAKING ============================ */
speaking: {
  part1: [
    'Let\u2019s talk about your work or studies. Do you work, or are you a student?',
    'What do you enjoy most about it?',
    'Now let\u2019s talk about music. What kind of music do you like?',
    'Did you learn to play an instrument when you were a child?',
    'Do you prefer listening to music alone or with other people?'
  ],
  topic: 'travel and tourism',
  part2: { card: 'Describe a place you have visited that you would like to go back to.', points: ['where it is','when you went there','what you did there'], last: 'and explain why you would like to go back.' },
  part3: [
    'Why do you think people enjoy visiting the same place again?',
    'How has tourism changed in your country in recent years?',
    'Do you think tourism does more good than harm to local communities?',
    'How might people travel for holidays in the future?'
  ]
}
};
