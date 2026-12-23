/* PrepEve IELTS Mock Test 1 - original content written by PrepEve in the format of the real IELTS test. */
window.PE_TEST = {
id: 1,
title: 'PrepEve IELTS Mock Test 1',
audio: '/assets/mock/audio/t1/',

/* ============================ LISTENING ============================ */
listening: { parts: [
{
  title: 'Part 1',
  intro: 'You will hear a man phoning a community centre to book a course. First, you have some time to look at questions 1 to 10.',
  groups: [{
    type: 'gap', from: 1, to: 10,
    instructions: 'Complete the form below. Write ONE WORD AND/OR A NUMBER for each answer.',
    html: '<h4>Riverside Community Centre &ndash; Course booking form</h4><table class="pe-form"><tr><td>Course:</td><td>Beginners&rsquo; photography</td></tr><tr><td>Surname:</td><td>Daniel [[1]]</td></tr><tr><td>Address:</td><td>47 [[2]] Street, Northfield</td></tr><tr><td>Postcode:</td><td>[[3]]</td></tr><tr><td>Day of class:</td><td>[[4]] morning</td></tr><tr><td>Start date:</td><td>[[5]] March</td></tr><tr><td>Cost for residents:</td><td>&pound;[[6]]</td></tr><tr><td>Must bring:</td><td>a camera and a [[7]]</td></tr><tr><td>Room:</td><td>Studio [[8]]</td></tr><tr><td>Free parking:</td><td>behind the [[9]]</td></tr><tr><td>Heard about course in:</td><td>a [[10]]</td></tr></table>'
  }],
  answers: {1:['okafor'],2:['wellington'],3:['bh7 2lp','bh72lp'],4:['saturday'],5:['14','14th','fourteenth'],6:['85','85.00'],7:['tripod'],8:['3','three'],9:['library'],10:['newspaper','local newspaper']},
  script: [
    ['F','Good morning, Riverside Community Centre. How can I help?'],
    ['M','Hi. I saw that you run photography courses, and I wanted to book a place on the one for beginners.'],
    ['F','Of course. The beginners\u2019 photography course. Can I take your name, please?'],
    ['M','Yes, it\u2019s Daniel. Daniel Okafor.'],
    ['F','Could you spell your surname for me?'],
    ['M','Sure. O, K, A, F, O, R.'],
    ['F','Thank you. And your address?'],
    ['M','It\u2019s 47 Wellington Street. That\u2019s W, E, L, L, I, N, G, T, O, N. In Northfield.'],
    ['F','And the postcode?'],
    ['M','B H 7, 2 L P.'],
    ['F','Lovely. Now, we run the course twice a week. There\u2019s a Wednesday evening group, but I\u2019m afraid that one is full. There are still places on Saturday morning.'],
    ['M','Saturday morning is actually better for me, so that\u2019s fine.'],
    ['F','Great. The Saturday group was meant to start on the 7th of March, but the tutor is away that week, so the first class will now be on the 14th of March.'],
    ['M','The 14th. OK.'],
    ['F','The full price is 95 pounds for the eight weeks, but as you live in Northfield, you get the residents\u2019 price, which is 85 pounds.'],
    ['M','That\u2019s good. Do I need to buy any equipment?'],
    ['F','You\u2019ll need your own camera, of course. It doesn\u2019t have to be expensive, and some people even use their phones. But the tutor does ask everyone to bring a tripod, because you\u2019ll be taking photos in low light. We have a few to borrow, but not enough for everyone.'],
    ['M','OK, I\u2019ll get one. Which room is it in?'],
    ['F','It was going to be Studio 1, but that\u2019s being painted, so you\u2019ll be in Studio 3, on the first floor.'],
    ['M','And is there parking?'],
    ['F','The car park at the front is pay and display, but if you go round the back, there\u2019s free parking behind the library.'],
    ['M','Perfect.'],
    ['F','Just one last question. Where did you hear about the course? We like to know which advertising works.'],
    ['M','My sister mentioned it, but I first saw it in the newspaper, the local one.'],
    ['F','Thank you, Mr Okafor. You\u2019re booked in.']
  ]
},
{
  title: 'Part 2',
  intro: 'You will hear the manager of a nature reserve talking on local radio about its volunteer programme. First, you have some time to look at questions 11 to 20.',
  groups: [
    { type: 'mcq', from: 11, to: 15, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:11, q:'Before it became a nature reserve, Greenhill was', o:['farmland.','a quarry.','a military site.']},
      {n:12, q:'How many volunteers does the reserve have at present?', o:['40','60','120']},
      {n:13, q:'In winter, volunteers mainly work on', o:['planting trees.','clearing ponds.','repairing paths.']},
      {n:14, q:'Volunteers must', o:['be over 16.','have some experience.','be able to come every week.']},
      {n:15, q:'What do new volunteers receive?', o:['a first-aid certificate','a discount in the caf\u00e9','free parking']}
    ]},
    { type: 'match', from: 16, to: 20, instructions: 'Where will each activity take place? Choose FIVE answers from the box and write the correct letter, A\u2013E, next to questions 16\u201320.',
      box: ['A  Visitor Centre','B  Lakeside','C  Woodland Trail','D  Meadow','E  Bird Hide'], letters:'ABCDE',
      items: [{n:16,q:'bat watching'},{n:17,q:'children\u2019s pond dipping'},{n:18,q:'photography exhibition'},{n:19,q:'wildflower survey'},{n:20,q:'early-morning bird count'}] }
  ],
  answers: {11:'B',12:'B',13:'C',14:'A',15:'A',16:'C',17:'B',18:'A',19:'D',20:'E'},
  script: [
    ['M','Thanks for having me on the programme. I\u2019m Peter Lang, and I manage Greenhill Nature Reserve. Many listeners think Greenhill has always been countryside, and it\u2019s true there were farms around it, and during the war the army used the road next to it. But the reserve itself was a quarry. Stone was taken from it for nearly a hundred years before it closed and slowly filled with water and plants.'],
    ['M','Our volunteers are the heart of the place. Last year we had about 40 of them. Thanks to a recruitment drive in the spring we now have 60, and our long-term aim is to reach 120.'],
    ['M','People often ask what volunteers actually do. In spring we plant trees, and in late summer some of the ponds need clearing. But in winter, when the ground is wet and visitors wear the surface away, nearly all the work is repairing paths.'],
    ['M','Who can volunteer? You don\u2019t need any experience; we train everyone. And we know people are busy, so you can come once a month or whenever suits you. The only rule is age: for insurance reasons, volunteers have to be over 16.'],
    ['M','As for what you get in return, I\u2019d love to say free parking, but the car park belongs to the council. The caf\u00e9 is run separately, so no discounts there either, I\u2019m afraid. What every new volunteer does get is a day\u2019s training that ends with a first-aid certificate.'],
    ['M','Now, we have a busy summer of events. Bat watching takes place at dusk along the Woodland Trail, where the bats feed under the trees. Many people expect it at the lake, but the bats there are too far away to see. The lake is where the children\u2019s pond dipping happens, with nets and trays provided. If it rains, the photography exhibition will still go ahead, because it\u2019s indoors in the Visitor Centre. In July we need help with a wildflower survey in the Meadow; no plant knowledge needed. And finally, the early-morning bird count starts at five a.m. from the Bird Hide, so bring a flask of coffee!']
  ]
},
{
  title: 'Part 3',
  intro: 'You will hear two students, Maya and Tom, discussing a presentation about food waste. First, you have some time to look at questions 21 to 30.',
  groups: [
    { type: 'mcq', from: 21, to: 25, instructions: 'Choose the correct letter, A, B or C.', items: [
      {n:21, q:'Why did the students choose food waste as their topic?', o:['Their tutor suggested it.','Maya saw the problem at her part-time job.','There was a lot of research available.']},
      {n:22, q:'Their survey showed that most food waste came from', o:['households.','restaurants.','supermarkets.']},
      {n:23, q:'Tom thinks the main weakness of their survey is that', o:['too few people answered it.','some questions were unclear.','only students took part.']},
      {n:24, q:'What visual aid do they decide to use?', o:['a short video','an infographic','a live demonstration']},
      {n:25, q:'They agree that their conclusion should', o:['recommend a food-sharing app.','call for action by the government.','summarise the main statistics.']}
    ]},
    { type: 'match', from: 26, to: 30, instructions: 'Who will do each task? Write the correct letter, A, B or C, next to questions 26\u201330.',
      box: ['A  Maya','B  Tom','C  both Maya and Tom'], letters:'ABC',
      items: [{n:26,q:'contact the local council'},{n:27,q:'design the slides'},{n:28,q:'practise the timing'},{n:29,q:'write the handout'},{n:30,q:'prepare answers to likely questions'}] }
  ],
  answers: {21:'B',22:'A',23:'C',24:'B',25:'A',26:'B',27:'A',28:'C',29:'A',30:'B'},
  script: [
    ['M','So, Maya, we should start planning the presentation. Remind me why we picked food waste? I know Dr Price gave us a list of topics.'],
    ['F','She did, but it wasn\u2019t on her list. It was really because of the caf\u00e9 where I work on Saturdays. I couldn\u2019t believe how much we threw away at closing time. And actually, finding good research has been harder than I expected.'],
    ['M','Right. And our survey results were a surprise. I assumed restaurants and supermarkets would be the worst.'],
    ['F','Me too, but over half of the waste people described came from their own homes, from food they bought and never ate.'],
    ['M','I\u2019m a bit worried about the survey though. We got over two hundred responses, which is plenty, and I think the questions were clear enough. The problem is everyone who answered was a student at this university. That\u2019s not exactly typical of the whole population.'],
    ['F','That\u2019s fair. We should mention it as a limitation. What about visuals? I thought about a video, but it would take ages to make.'],
    ['M','And a live demonstration might go wrong. I think one clear infographic showing where the waste comes from would work best.'],
    ['F','Agreed. And for the conclusion, I don\u2019t want to just repeat statistics.'],
    ['M','We could say the government should do more.'],
    ['F','Everyone says that. I\u2019d rather end with something practical, like recommending a food-sharing app that people can use tomorrow.'],
    ['M','OK, I\u2019m happy with that. So, who does what? Someone needs to contact the local council for their recycling figures.'],
    ['F','You\u2019re better on the phone than me, Tom.'],
    ['M','Fine, I\u2019ll call them. Can you design the slides? You\u2019re much better at that.'],
    ['F','Sure. We\u2019ll both need to practise the timing together, though, because we only have fifteen minutes.'],
    ['M','Definitely. And the handout?'],
    ['F','I\u2019ll write it, since I\u2019m doing the slides anyway and they should match.'],
    ['M','Then I\u2019ll prepare answers to the questions people are likely to ask at the end.']
  ]
},
{
  title: 'Part 4',
  intro: 'You will hear part of a lecture about salt marshes. First, you have some time to look at questions 31 to 40.',
  groups: [{
    type: 'gap', from: 31, to: 40,
    instructions: 'Complete the notes below. Write ONE WORD ONLY for each answer.',
    html: '<h4>Salt marshes</h4><p><b>What they are</b></p><ul><li>coastal areas that are regularly flooded by the [[31]]</li><li>plants must be able to survive high levels of [[32]]</li><li>grasses trap [[33]], which slowly raises the height of the marsh</li></ul><p><b>Why they matter</b></p><ul><li>store carbon up to four times faster than tropical [[34]]</li><li>protect the coast by reducing the energy of [[35]]</li><li>act as a nursery for young [[36]]</li></ul><p><b>Threats</b></p><ul><li>in the past, many were lost to [[37]] for farmland</li><li>rising sea levels cause &ldquo;coastal [[38]]&rdquo;</li></ul><p><b>Restoration</b></p><ul><li>&ldquo;managed realignment&rdquo;: old sea [[39]] are removed</li><li>progress is monitored using [[40]]</li></ul>'
  }],
  answers: {31:['tide','tides','sea'],32:['salt','salinity'],33:['sediment','mud'],34:['forests','forest','rainforests'],35:['waves'],36:['fish'],37:['drainage'],38:['squeeze'],39:['walls'],40:['drones']},
  script: [
    ['M','Today we\u2019re looking at salt marshes, which are some of the most productive habitats on Earth, and also some of the least appreciated.'],
    ['M','A salt marsh is an area of coastal land that is covered by the tide, usually twice a day. This means the plants there face a challenge most plants could never survive: high levels of salt. Species such as cordgrass have special glands that push salt back out through their leaves.'],
    ['M','These grasses do something else that is important. As the tide comes in, it carries mud and fine particles. The grass slows the water down, so this sediment drops and is trapped among the stems. Over many years, this slowly raises the height of the marsh.'],
    ['M','Why should we care? First, carbon. Salt marshes lock carbon into their soils very efficiently, up to four times faster than tropical forests, which surprises many people. Second, they are natural sea defences. A wide marsh reduces the energy of waves before they reach the coast, which means sea walls behind them can be smaller and cheaper. Third, they are nurseries. Young fish shelter in the marsh channels, safe from larger predators, before moving out to sea.'],
    ['M','Unfortunately, we have lost a great deal of this habitat. Historically, the biggest cause was drainage, to create new farmland. Today, the main threat is rising sea levels. Normally a marsh would move inland as the sea rises, but where there are roads or buildings behind it, it is trapped and gradually disappears. Scientists call this coastal squeeze.'],
    ['M','The good news is that marshes can be restored. The most common method is called managed realignment. Engineers deliberately remove old sea walls and let the sea flood low-lying fields, and a new marsh forms within a few years. To check how the new marsh is developing, researchers now use drones, which can photograph a whole site in an afternoon.']
  ]
}
]},

/* ============================ READING: ACADEMIC ============================ */
readingA: { passages: [
{
  title: 'Reading Passage 1',
  heading: 'Bees on the rooftops',
  text: '<p>Twenty years ago, a beehive on a city rooftop would have been seen as an eccentric hobby. Today, hives sit on top of office blocks, hotels and even opera houses in cities from London to Tokyo. Urban beekeeping has grown so quickly that in some districts there are now more hives per square kilometre than in the surrounding countryside.</p><p>Part of the attraction is that cities can be surprisingly good places for bees. Gardens, parks, street trees and window boxes provide a wide variety of flowers, and they bloom over a longer season than many farm crops. Urban areas also tend to be a few degrees warmer than rural ones, which allows colonies to remain active later in the year. Perhaps most importantly, city plants are rarely sprayed with the pesticides that are widely used in agriculture.</p><p>Honey from city hives has gained a reputation for quality. Because bees collect nectar from hundreds of different plant species, urban honey often has a complex flavour that changes from month to month. Tests carried out in Paris found no harmful levels of pollution in honey from city hives, as bees appear to filter out many contaminants before the nectar is stored.</p><p>However, some scientists have begun to question whether the boom is good for wildlife. The honeybee is just one of more than 250 bee species found in Britain, and most of the others are solitary bees that do not live in hives or produce honey. A study in London concluded that the number of honeybee colonies in the city had grown faster than the supply of flowers. Where there are too many hives, honeybees may take nectar and pollen that wild bees need, and diseases can spread more easily between colonies.</p><p>For this reason, several cities now advise people who want to help bees to plant flowers rather than install hives. In Zurich, the authorities have published maps showing where hive numbers are already high. Some experienced beekeepers also argue that a hive should not be treated as a decoration: a colony needs regular inspections, and a neglected hive can produce swarms that alarm the public.</p><p>Supporters of urban beekeeping accept these concerns but point to its educational value. Schools that keep bees report that pupils become more interested in nature, and companies say hives on their roofs encourage staff to think about the environment. The challenge, they say, is not to stop urban beekeeping but to make sure it grows no faster than the flowers it depends on.</p>',
  groups: [
    { type: 'tfng', from: 1, to: 6, instructions: 'Do the following statements agree with the information given in Reading Passage 1? Choose TRUE if the statement agrees with the information, FALSE if the statement contradicts the information, NOT GIVEN if there is no information on this.', items: [
      {n:1,q:'Some city districts have more hives per square kilometre than nearby rural areas.'},
      {n:2,q:'Flowers in cities bloom for a shorter period than most farm crops.'},
      {n:3,q:'Bee colonies in cities can stay active later in the year because of higher temperatures.'},
      {n:4,q:'Honey from city hives in Paris was found to contain dangerous levels of pollution.'},
      {n:5,q:'Most bee species in Britain live in hives.'},
      {n:6,q:'Urban beekeepers in London earn more from honey than rural beekeepers.'}
    ]},
    { type: 'gap', from: 7, to: 13, instructions: 'Complete the notes below. Choose NO MORE THAN TWO WORDS from the passage for each answer.',
      html: '<h4>Concerns about urban beekeeping</h4><ul><li>A London study found that colonies increased faster than the supply of [[7]].</li><li>Too many hives: honeybees may take food needed by [[8]]; [[9]] can spread between colonies.</li><li>Advice in several cities: plant flowers instead of installing [[10]].</li><li>Zurich has published [[11]] showing where hive numbers are high.</li><li>A neglected hive may produce [[12]] that frighten people.</li><li>Supporters stress the [[13]] value of keeping bees.</li></ul>' }
  ]
},
{
  title: 'Reading Passage 2',
  heading: 'Mapping the world before satellites',
  text: '<p><b>A</b> Today almost anyone can see a detailed map of any place on Earth on a phone. It is easy to forget that, until the twentieth century, accurate maps were rare, expensive and often secret. Producing them required years of patient fieldwork, careful mathematics and, frequently, considerable personal risk.</p><p><b>B</b> The most important technique was triangulation. Surveyors measured one straight line on the ground, called a baseline, with great accuracy, often using metal chains laid end to end. From each end of the baseline they measured the angle to a distant landmark. With one known length and two angles, the other sides of the triangle could be calculated, and each new side became the base of the next triangle. In this way, a network of triangles could be extended across an entire country.</p><p><b>C</b> The Great Trigonometrical Survey of India, begun in 1802, is perhaps the most ambitious example. Over seven decades, teams carried instruments weighing half a tonne across deserts, jungles and mountains. To see over trees and hills, they built towers up to 15 metres high. One of the survey\u2019s by-products was the measurement of the world\u2019s highest peak, later named Everest, whose height was calculated to within a few metres of today\u2019s figure.</p><p><b>D</b> Accuracy depended on more than mathematics. Temperature changed the length of measuring chains, so they had to be kept in the shade and checked repeatedly. Light bends as it passes through air of different temperatures, which could distort angle measurements, so surveyors often worked at night, using bright lamps as targets. Even the curvature of the Earth had to be included in the calculations once distances became large.</p><p><b>E</b> Governments had strong reasons to pay for this work. Accurate maps allowed taxes on land to be assessed fairly, helped engineers plan roads, canals and railways, and gave armies a clear advantage. For this last reason, many national surveys were run by the military, and their maps were not sold to the public for decades.</p><p><b>F</b> In the twentieth century, aerial photography began to replace much of this ground work. Photographs taken from aircraft flying in straight lines could be overlapped and measured, a technique called photogrammetry. However, ground surveys did not disappear: every aerial map still needed a set of precisely known points on the ground to fix the photographs in the right place.</p><p><b>G</b> Satellite systems such as GPS have now made positioning almost effortless, yet the old surveys remain valuable. Historians use them to study how landscapes, coastlines and cities have changed, and some modern height measurements are still connected to stone markers placed by surveyors more than a century ago.</p>',
  groups: [
    { type: 'headings', from: 14, to: 19, instructions: 'Reading Passage 2 has seven paragraphs, A\u2013G. Choose the correct heading for paragraphs B\u2013G from the list of headings below.',
      list: ['i  Why states funded map-making','ii  A method built from one careful measurement','iii  The dangers faced by early surveyors','iv  Overcoming natural sources of error','v  A long project with a famous result','vi  How old work still has uses today','vii  A new view from above','viii  The high cost of modern maps'],
      items: [{n:14,q:'Paragraph B'},{n:15,q:'Paragraph C'},{n:16,q:'Paragraph D'},{n:17,q:'Paragraph E'},{n:18,q:'Paragraph F'},{n:19,q:'Paragraph G'}] },
    { type: 'mcq', from: 20, to: 22, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:20, q:'Surveyors in India built towers in order to', o:['store heavy instruments.','see over obstacles.','measure the height of mountains.','protect their teams at night.']},
      {n:21, q:'Why did surveyors often take measurements at night?', o:['Chains were easier to see.','Daytime heat could change the path of light.','They needed to avoid soldiers.','Lamps were cheaper than daytime assistants.']},
      {n:22, q:'Many military maps were not sold to the public because', o:['they were too expensive to print.','they contained mistakes.','they gave an advantage in war.','the public had no interest in them.']}
    ]},
    { type: 'gap', from: 23, to: 26, instructions: 'Complete the summary below. Choose ONE WORD ONLY from the passage for each answer.',
      html: '<p>In the twentieth century, [[23]] taken from aircraft began to replace much of the work done on the ground. This technique is known as [[24]]. Even so, precisely known [[25]] on the ground were still needed. Today, [[26]] use the old surveys to study how places have changed over time.</p>' }
  ]
},
{
  title: 'Reading Passage 3',
  heading: 'Is handwriting worth saving?',
  text: '<p>In many classrooms around the world, the pencil is losing ground to the keyboard. Several education systems have reduced the time spent teaching joined-up handwriting, arguing that typing is the skill young people will actually need at work. Some commentators have gone further, suggesting that teaching handwriting is now as outdated as teaching children to use a slide rule.</p><p>Yet a growing body of research suggests that the act of forming letters by hand may have benefits that typing does not. In one widely discussed experiment, university students were asked to take notes during a lecture, either on a laptop or with pen and paper. Those using laptops wrote more words, but they tended to copy the lecturer\u2019s sentences almost exactly. Students writing by hand could not keep up, so they had to decide what was important and put it into their own words. When tested later, the handwriting group performed better on questions that required understanding rather than simple recall.</p><p>Studies of young children point in a similar direction. Brain scans of five-year-olds who had practised writing letters by hand showed more activity in areas linked to reading than in children who had practised by typing or tracing. Researchers suggest that the slight variation in each handwritten letter forces the brain to recognise what different versions of a letter have in common, which may strengthen early reading skills.</p><p>I find these results persuasive, but I think they are sometimes misused. They do not show that keyboards damage learning; they show that the way we use a tool matters. A student who types notes thoughtfully, summarising rather than copying, may well do as well as one using a pen. Nor do the studies prove that the beautiful joined-up script taught to earlier generations has any special value. Much of the benefit seems to come from producing letters by hand at all, whatever they look like.</p><p>There are also practical arguments that are rarely mentioned. Handwriting needs no battery, no software update and no internet connection, and in many countries important exams are still written on paper. A child who cannot write quickly and legibly by hand is at a real disadvantage in these settings, however good their typing may be.</p><p>The sensible conclusion, in my view, is not a battle between pen and keyboard. Children should learn to write fluently by hand in their early years, when it appears to support reading, and should then learn to type well. What schools should avoid is dropping handwriting simply because it seems old-fashioned, before the evidence is fully understood.</p>',
  groups: [
    { type: 'mcq', from: 27, to: 30, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:27, q:'In the lecture experiment, students using laptops', o:['wrote fewer words than other students.','understood the lecture better.','tended to copy what the lecturer said.','were unable to keep up with the lecture.']},
      {n:28, q:'Students who wrote by hand did better on questions that tested', o:['memory of facts.','understanding.','spelling.','speed of writing.']},
      {n:29, q:'According to researchers, variation in handwritten letters may', o:['confuse young readers.','help children recognise letters.','slow down early reading.','make writing harder to read.']},
      {n:30, q:'The writer mentions exams to show that', o:['paper exams will soon disappear.','typing is a more important skill.','handwriting still has practical importance.','children write too slowly.']}
    ]},
    { type: 'tfng', yn: true, from: 31, to: 35, instructions: 'Do the following statements agree with the views of the writer in Reading Passage 3? Choose YES if the statement agrees with the views of the writer, NO if the statement contradicts the views of the writer, NOT GIVEN if it is impossible to say what the writer thinks about this.', items: [
      {n:31,q:'The research on handwriting is often interpreted incorrectly.'},
      {n:32,q:'Using a keyboard harms students\u2019 learning.'},
      {n:33,q:'Joined-up handwriting has special benefits that other handwriting does not.'},
      {n:34,q:'Teachers find handwriting lessons more enjoyable than typing lessons.'},
      {n:35,q:'Schools should not stop teaching handwriting only because it seems old-fashioned.'}
    ]},
    { type: 'match', from: 36, to: 40, instructions: 'Complete each sentence with the correct ending, A\u2013G.',
      box: ['A  because exams in many countries are still on paper.','B  if they summarise rather than copy.','C  before the evidence is fully understood.','D  because typing is needed at work.','E  when they practised writing letters by hand.','F  because they could not write fast enough to copy.','G  as long as they use expensive equipment.'], letters:'ABCDEFG',
      items: [
        {n:36,q:'Some education systems have reduced handwriting lessons'},
        {n:37,q:'Students writing by hand had to choose what was important'},
        {n:38,q:'Young children showed more brain activity linked to reading'},
        {n:39,q:'Students taking notes on a laptop may still do well'},
        {n:40,q:'The writer warns against dropping handwriting'}
      ] }
  ]
}
],
answers: {1:'TRUE',2:'FALSE',3:'TRUE',4:'FALSE',5:'FALSE',6:'NOT GIVEN',7:['flowers'],8:['wild bees'],9:['diseases','disease'],10:['hives'],11:['maps'],12:['swarms'],13:['educational'],
14:'ii',15:'v',16:'iv',17:'i',18:'vii',19:'vi',20:'B',21:'B',22:'C',23:['photographs','photos'],24:['photogrammetry'],25:['points'],26:['historians'],
27:'C',28:'B',29:'B',30:'C',31:'YES',32:'NO',33:'NO',34:'NOT GIVEN',35:'YES',36:'D',37:'F',38:'E',39:'B',40:'C'}
},

/* ============================ READING: GENERAL TRAINING ============================ */
readingG: { passages: [
{
  title: 'Section 1',
  heading: 'Gyms in Eastbridge &amp; Library update',
  text: '<h4>Five gyms in Eastbridge</h4><p><b>A  Powerhouse Fitness</b> Open 24 hours, 7 days a week. Large weights area. Members can bring one guest free each month. No classes. Monthly fee \u00a335.</p><p><b>B  Riverside Leisure Club</b> Indoor pool, sauna and tennis courts. Family membership available. Free car park for members. Opens 6 a.m. to 10 p.m. Monthly fee \u00a352.</p><p><b>C  Studio Move</b> Small classes only: yoga, pilates and dance. Beginners welcome, and your first class is free. Pay per class (\u00a38) or \u00a340 a month for unlimited classes.</p><p><b>D  Eastbridge Council Sports Centre</b> Gym, swimming pool and sports hall. Reduced prices for students and people over 60. Children\u2019s swimming lessons on Saturday mornings. Monthly fee \u00a324.</p><p><b>E  CoreBox</b> Boxing-based fitness. Every member gets a personal training plan and a progress check every month. Showers but no lockers. Monthly fee \u00a345.</p><h4>Eastbridge Library: changes from 1 April</h4><p>The library will open at 9 a.m. instead of 10 a.m. from Monday to Friday. Saturday hours stay the same. Members can now borrow up to 15 items at a time, up from 10. Fines for late returns on children\u2019s books have been removed, but fines still apply to adult books. The computer room will close for two weeks in April while new equipment is installed. During this time, laptops can be borrowed for use inside the library. The caf\u00e9 is moving to the ground floor and will now be run by a local charity.</p>',
  groups: [
    { type: 'match', from: 1, to: 7, instructions: 'Look at the five gyms, A\u2013E. For which gym are the following statements true? You may use any letter more than once.', box: ['A  Powerhouse Fitness','B  Riverside Leisure Club','C  Studio Move','D  Eastbridge Council Sports Centre','E  CoreBox'], letters:'ABCDE',
      items: [{n:1,q:'You can try a session without paying.'},{n:2,q:'It is the cheapest monthly option.'},{n:3,q:'Members can park for free.'},{n:4,q:'You can go there in the middle of the night.'},{n:5,q:'Members get a plan made for them.'},{n:6,q:'There are discounts for older people.'},{n:7,q:'You can bring a friend without paying extra.'}] },
    { type: 'tfng', from: 8, to: 14, instructions: 'Do the following statements agree with the information about the library? Choose TRUE, FALSE or NOT GIVEN.', items: [
      {n:8,q:'The library will open earlier on weekdays.'},
      {n:9,q:'The library will open longer on Saturdays.'},
      {n:10,q:'Members will be able to borrow more items than before.'},
      {n:11,q:'There will be no fines for any late books.'},
      {n:12,q:'The computer room will be closed for a fortnight.'},
      {n:13,q:'Laptops can be taken home while the computer room is closed.'},
      {n:14,q:'The caf\u00e9 prices will go down.'}
    ]}
  ]
},
{
  title: 'Section 2',
  heading: 'Starting work at Harbourline Logistics',
  text: '<h4>Your first week</h4><p>On your first morning, please report to reception at 8.30 a.m. and ask for the HR team. You will receive your ID card, which you must wear at all times on site. If you lose it, report this to security immediately; a replacement costs \u00a310.</p><p>Your first two days are spent in induction training, which covers company policies, the IT system and health and safety. You will then be introduced to your team leader, who will act as your mentor for your first three months. At the end of this period, you will have a probation review.</p><p>Working hours are 8.30 a.m. to 5 p.m., with a one-hour lunch break. Staff may start work up to one hour earlier or later by agreement with their team leader. Overtime must be approved in advance and is paid at one and a half times the normal hourly rate.</p><p>Holiday requests should be made through the staff app at least four weeks in advance. During December, when the warehouse is busiest, holiday is only allowed in exceptional circumstances.</p><h4>Manual handling: keeping yourself safe</h4><p>Many injuries at work happen when people lift or carry loads. Before lifting, check the weight of the item, which is usually printed on the box. If a load is over 20 kilograms, ask a colleague to help or use a trolley. Plan your route and remove anything you could trip over.</p><p>When lifting, stand with your feet apart and bend your knees, not your back. Keep the load close to your waist and avoid twisting your body; turn by moving your feet instead. If you feel any pain, stop and report it to your supervisor, even if it seems minor. All injuries, however small, must be recorded in the accident book kept in the staff room.</p>',
  groups: [
    { type: 'gap', from: 15, to: 21, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS AND/OR A NUMBER from the text for each answer.',
      html: '<ol class="pe-ol" start="15"><li>On the first day, new staff should go to [[15]] at 8.30 a.m.</li><li>A lost ID card must be reported to [[16]].</li><li>Induction training lasts for [[17]].</li><li>A team leader acts as a [[18]] for the first three months.</li><li>After three months there is a [[19]].</li><li>Overtime is paid at [[20]] times the normal hourly rate.</li><li>Holiday must be requested through the [[21]].</li></ol>' },
    { type: 'gap', from: 22, to: 27, instructions: 'Complete the notes below. Choose ONE WORD ONLY from the text for each answer.',
      html: '<h4>Safe lifting</h4><ul><li>Before lifting: check the [[22]] of the item</li><li>Loads over 20 kg: get help or use a [[23]]</li><li>Bend your [[24]], not your back</li><li>Keep the load close to your [[25]]</li><li>Avoid [[26]] your body</li><li>Record all injuries in the accident [[27]]</li></ul>' }
  ]
},
{
  title: 'Section 3',
  heading: 'The last lighthouse keepers',
  text: '<p><b>A</b> For more than two centuries, lighthouses around the coasts of Britain were looked after by keepers who lived beside, or inside, the towers they served. Their main duty was simple to describe but exhausting to carry out: the light had to shine every night, from sunset to sunrise, without fail. A single failure could cost a ship and everyone on board.</p><p><b>B</b> Keepers usually worked in teams of three, taking turns to watch the light through the night. Before electricity, lamps burned oil, and the wick had to be trimmed every few hours to keep the flame bright, which is why keepers were sometimes called \u201cwickies\u201d. The large glass lenses also had to be cleaned every day, because salt and soot quickly reduced the strength of the beam.</p><p><b>C</b> Life on offshore lighthouses, built on rocks far from land, was especially demanding. Keepers spent up to two months at a time on the rock, and bad weather could delay the boat that brought them home by several weeks. Food was stored in tins, and fresh water was collected from rain. Many keepers filled their spare hours with hobbies such as model-making, reading or learning languages by post.</p><p><b>D</b> On shore stations, keepers often lived with their families. Children grew up in cottages beside the tower, sometimes walking several miles to the nearest school. Wives frequently shared the work without being paid for it, and there are records of women who kept the light burning for weeks when their husbands were ill.</p><p><b>E</b> From the 1960s onwards, automation gradually replaced the keepers. Electric lamps, automatic bulb changers and remote monitoring meant that a light could be controlled from an office many miles away. The last keepers left the North Foreland lighthouse in Kent in 1998, ending a way of life that had lasted for generations.</p><p><b>F</b> Many former keepers have mixed feelings about the change. They accept that automation is cheaper and reliable, but some argue that a person on the spot could notice things a machine cannot, such as a small boat in trouble. Several lighthouses are now museums or holiday homes, and former keepers are often invited to share their memories with visitors.</p>',
  groups: [
    { type: 'headings', from: 28, to: 33, instructions: 'The text has six paragraphs, A\u2013F. Choose the correct heading for each paragraph from the list of headings below.',
      list: ['i  Family life on land','ii  The end of an era','iii  The one rule that could not be broken','iv  Routine tasks to keep the beam strong','v  Isolation far out at sea','vi  Different views on the change','vii  How lighthouses were built'],
      items: [{n:28,q:'Paragraph A'},{n:29,q:'Paragraph B'},{n:30,q:'Paragraph C'},{n:31,q:'Paragraph D'},{n:32,q:'Paragraph E'},{n:33,q:'Paragraph F'}] },
    { type: 'mcq', from: 34, to: 37, instructions: 'Choose the correct letter, A, B, C or D.', items: [
      {n:34, q:'Keepers were called \u201cwickies\u201d because they', o:['lit the lamp at sunset.','regularly trimmed the lamp wick.','worked in teams of three.','cleaned the glass every day.']},
      {n:35, q:'On offshore lighthouses, keepers', o:['always returned home on time.','grew their own vegetables.','got fresh water from rain.','lived with their children.']},
      {n:36, q:'What does the text say about keepers\u2019 wives?', o:['They were paid half a keeper\u2019s wage.','They often helped with the work.','They were not allowed to live at the station.','They taught at local schools.']},
      {n:37, q:'Some former keepers believe that', o:['automation is too expensive.','machines are unreliable.','people can notice dangers machines cannot.','lighthouses should not become museums.']}
    ]},
    { type: 'gap', from: 38, to: 40, instructions: 'Complete the sentences below. Choose NO MORE THAN TWO WORDS from the text for each answer.',
      html: '<ol class="pe-ol" start="38"><li>Keepers on offshore stations could stay on the rock for up to [[38]].</li><li>Some keepers learned [[39]] by post in their spare time.</li><li>The last keepers left North Foreland lighthouse in [[40]].</li></ol>' }
  ]
}
],
answers: {1:'C',2:'D',3:'B',4:'A',5:'E',6:'D',7:'A',8:'TRUE',9:'FALSE',10:'TRUE',11:'FALSE',12:'TRUE',13:'FALSE',14:'NOT GIVEN',
15:['reception'],16:['security'],17:['two days','2 days'],18:['mentor'],19:['probation review'],20:['one and a half','1.5','one-and-a-half'],21:['staff app','app'],22:['weight'],23:['trolley'],24:['knees'],25:['waist'],26:['twisting'],27:['book'],
28:'iii',29:'iv',30:'v',31:'i',32:'ii',33:'vi',34:'B',35:'C',36:'B',37:'C',38:['two months','2 months'],39:['languages'],40:['1998']}
},

/* ============================ WRITING ============================ */
writing: {
  academic: {
    t1: { prompt: 'The chart below shows the percentage of households with internet access in four countries in 2000, 2010 and 2020.<br><br>Summarise the information by selecting and reporting the main features, and make comparisons where relevant.<br><br>Write at least 150 words.',
      chart: { title: 'Households with internet access (%)', years: ['2000','2010','2020'], series: [['Canada',[42,79,94]],['Brazil',[6,38,83]],['India',[1,8,51]],['UK',[25,73,96]]] } },
    t2: { prompt: 'Some people believe that unpaid community service should be a compulsory part of high school programmes (for example, working for a charity, improving the neighbourhood or teaching sports to younger children).<br><br>To what extent do you agree or disagree?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  },
  gt: {
    t1: { prompt: 'Your employer recently sent you on a training course.<br><br>Write a letter to your manager. In your letter<ul><li>describe the course you attended</li><li>explain how it has helped you in your work</li><li>suggest one way the course could be improved</li></ul>Write at least 150 words. You do NOT need to write any addresses.<br><br>Begin your letter as follows: <i>Dear ...,</i>' },
    t2: { prompt: 'In many countries, more and more people now work from home for some or all of the week.<br><br>Do the advantages of this development outweigh the disadvantages?<br><br>Give reasons for your answer and include any relevant examples from your own knowledge or experience.<br><br>Write at least 250 words.' }
  }
},

/* ============================ SPEAKING ============================ */
speaking: {
  part1: [
    'Let\u2019s talk about where you live. Do you live in a house or an apartment?',
    'What do you like most about the area where you live?',
    'Now let\u2019s talk about the weather. What kind of weather do you enjoy most?',
    'Does the weather ever change your plans? Why?',
    'Do you prefer to spend time indoors or outdoors when it\u2019s hot?'
  ],
  topic: 'learning skills',
  part2: { card: 'Describe a skill you learned as an adult.', points: ['what the skill is','when and how you learned it','how difficult it was to learn'], last: 'and explain how this skill has been useful to you.' },
  part3: [
    'Why do you think some adults find it hard to learn new skills?',
    'Is it better to learn a skill from a teacher or from online videos? Why?',
    'Which skills do you think will be most important for young people in the future?',
    'Should employers pay for their staff to learn new skills? Why or why not?'
  ]
}
};
