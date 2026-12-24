/* PrepEve French practice test 5 (TEF Canada / TCF Canada style). Original content written for PrepEve.
   All people, places, companies and figures are fictional.
   Listening scripts are data: each line is [voice, speaker, text], voice F = female, M = male.
   Recorded audio: set `audio` to a folder (for example '/assets/mock-fr/audio/test5/') holding
   co-intro.mp3 and one file per recording named after its id (co01.mp3 ... co10.mp3, each including
   the "Document N" announcement). Any file that is missing falls back to browser speech. */
window.PE_TEST = {
  id: 'fr5',
  title: 'French Practice Test 5 (TEF & TCF Canada)',
  audio: null,

  co: {
    intro: "Épreuve de compréhension orale. Vous allez entendre dix documents. Chaque document est diffusé une seule fois. Lisez les questions, écoutez le document, puis choisissez la bonne réponse.",
    clips: [
      { id: 'co01', title: 'Document 1', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A voicemail message.',
        script: [['M', 'Employé', "Bonjour, madame Petrov. Ici la compagnie Chaleur Plus. Notre technicien passera chez vous demain matin, entre huit heures et dix heures, pour réparer le chauffage. Si vous devez sortir, laissez votre clé à un voisin. Inutile de nous rappeler. La réparation ne vous coûtera rien. Bonne journée !"]],
        items: [
          { n: 1, lvl: 'A2', q: 'Que doit faire madame Petrov si elle n’est pas chez elle demain matin ?',
            o: ['Rappeler la compagnie.', 'Proposer un autre jour.', 'Donner sa clé à un voisin.', 'Payer la réparation à l’avance.'], a: 'C',
            why: '« Si vous devez sortir, laissez votre clé à un voisin. » He says there is no need to call back (« inutile de nous rappeler ») and the repair is free.' }
        ] },
      { id: 'co02', title: 'Document 2', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'An announcement on a plane.',
        script: [['F', 'Commandante de bord', "Mesdames et messieurs, nous arriverons à Halifax dans vingt minutes. Il y fait beau et doux. Veuillez retourner à votre place et attacher votre ceinture. Laissez vos sacs dans les compartiments à bagages jusqu'à l'arrêt complet de l'avion. Merci."]],
        items: [
          { n: 2, lvl: 'A2', q: 'Que doivent faire les passagers maintenant ?',
            o: ['S’asseoir et s’attacher.', 'Prendre leurs bagages.', 'Mettre leur manteau.', 'Se préparer à descendre.'], a: 'A',
            why: '« Veuillez retourner à votre place et attacher votre ceinture. » The bags must stay where they are « jusqu’à l’arrêt complet de l’avion ».' }
        ] },
      { id: 'co03', title: 'Document 3', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'Two colleagues talk.',
        script: [
          ['M', 'Collègue', "Alors, ces vacances à la mer ?"],
          ['F', 'Collègue', "On n'est pas partis ! La voiture est tombée en panne la veille. Mes parents nous ont proposé de venir chez eux, mais on a préféré profiter de notre jardin."],
          ['M', 'Collègue', "C'est bien aussi !"]],
        items: [
          { n: 3, lvl: 'A2', q: 'Où la femme a-t-elle passé ses vacances ?',
            o: ['Au bord de la mer.', 'Chez ses parents.', 'Chez elle.', 'À l’hôtel.'], a: 'C',
            why: 'The car broke down, so « on n’est pas partis »; they enjoyed « notre jardin » (their own garden). Her parents invited them, but they preferred to stay at home.' }
        ] },
      { id: 'co04', title: 'Document 4', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A traffic report on the radio.',
        script: [['F', 'Présentatrice', "Il est sept heures trente. Un camion est en panne sur le pont des Cascades, en direction du centre-ville. Comptez quarante minutes d'attente ! Passez plutôt par le tunnel, où la circulation est normale. La route de l'aéroport, elle, est de nouveau ouverte, mais attention au brouillard. Bonne route !"]],
        items: [
          { n: 4, lvl: 'A2', q: 'Que conseille-t-on aux automobilistes qui vont au centre-ville ?',
            o: ['De passer par le pont.', 'De partir quarante minutes plus tard.', 'De prendre la route de l’aéroport.', 'De prendre le tunnel.'], a: 'D',
            why: 'There is a broken-down lorry on the bridge, so « passez plutôt par le tunnel ». Forty minutes is the waiting time on the bridge.' }
        ] },
      { id: 'co05', title: 'Document 5', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A voicemail from a colleague.',
        script: [['M', 'Vincent', "Elena, c'est Vincent, du bureau. Je suis désolé : ce soir, j'ai pris ton manteau à la place du mien ! Ils se ressemblent beaucoup, mais j'ai trouvé tes gants dans la poche. Je te le rapporte demain matin. Encore pardon !"]],
        items: [
          { n: 5, lvl: 'A2', q: 'Qu’est-ce que Vincent a fait ?',
            o: ['Il a perdu son manteau.', 'Il est parti avec le manteau d’Elena.', 'Il a oublié ses gants au bureau.', 'Il a acheté le même manteau qu’Elena.'], a: 'B',
            why: '« J’ai pris ton manteau à la place du mien »: he took hers by mistake because « ils se ressemblent beaucoup ». The gloves in the pocket are hers, not his.' }
        ] },
      { id: 'co06', title: 'Document 6', type: 'Conversations', acc: 'CA', read: 15, answer: 12,
        intro: 'A conversation at a shop counter.',
        script: [
          ['F', 'Cliente', "Bonjour. J'ai acheté cette cafetière ici la semaine dernière et j'aimerais la rapporter."],
          ['M', 'Vendeur', "Elle ne marche pas ?"],
          ['F', 'Cliente', "Si, sûrement, je ne l'ai même pas ouverte. Mais ma sœur m'a offert exactement la même pour mon anniversaire !"],
          ['M', 'Vendeur', "Je vois. Comme elle était en solde, je ne peux pas vous rembourser. Je peux vous proposer un échange, ou une carte-cadeau de soixante-dix dollars."],
          ['F', 'Cliente', "Un échange, pourquoi pas ? J'ai besoin d'une bouilloire."],
          ['M', 'Vendeur', "Il ne me reste que celle qui est en vitrine. Les autres arriveront dans un mois."],
          ['F', 'Cliente', "Ah non, j'en voudrais une neuve, dans sa boîte. Donnez-moi plutôt la carte-cadeau. Je reviendrai le mois prochain."],
          ['M', 'Vendeur', "Très bien. Vous avez votre reçu ?"],
          ['F', 'Cliente', "Oui, le voici."]],
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi la cliente rapporte-t-elle la cafetière ?',
            o: ['Elle en a reçu une autre.', 'L’appareil fonctionne mal.', 'Elle l’a trouvée moins chère ailleurs.', 'Elle préfère un autre modèle.'], a: 'A',
            why: 'Her sister gave her « exactement la même » for her birthday. She has not even opened this one, so there is nothing wrong with it.' },
          { n: 7, lvl: 'B1', q: 'Avec quoi la cliente repart-elle ?',
            o: ['Soixante-dix dollars en argent.', 'Une carte-cadeau.', 'Une bouilloire neuve.', 'Un appareil en solde.'], a: 'B',
            why: 'She asks for « plutôt la carte-cadeau ». A refund is impossible because the coffee maker was « en solde », and the new kettles arrive only « dans un mois ».' }
        ] },
      { id: 'co07', title: 'Document 7', type: 'Conversations', acc: 'FR', read: 15, answer: 12,
        intro: 'Two friends talk about work.',
        script: [
          ['M', 'Julien', "Samira, il paraît que tu quittes la banque ?"],
          ['F', 'Samira', "Oui ! En septembre, je commence une formation de menuisière."],
          ['M', 'Julien', "Toi, menuisière ? Mais tu gagnes bien ta vie !"],
          ['F', 'Samira', "C'est vrai, et mes collègues sont adorables. Mais quand mon fils me demande ce que j'ai fait de ma journée, je ne sais jamais quoi répondre. J'ai envie de fabriquer des choses de mes mains."],
          ['M', 'Julien', "Et tu vas t'en sortir, pour l'argent ?"],
          ['F', 'Samira', "J'ai fait des économies. Le problème, c'est plutôt que les cours commencent à sept heures. Mon mari part encore plus tôt, alors qui va s'occuper du petit le matin ?"],
          ['M', 'Julien', "L'école est sur mon chemin. Je peux le déposer avec ma fille."],
          ['F', 'Samira', "Tu ferais ça ? Tu me sauves la vie !"]],
        items: [
          { n: 8, lvl: 'B1', q: 'Pourquoi Samira change-t-elle de travail ?',
            o: ['Elle ne s’entend pas avec ses collègues.', 'Elle voudrait être mieux payée.', 'Elle veut commencer plus tard le matin.', 'Elle rêve d’un métier plus concret.'], a: 'D',
            why: 'She wants to « fabriquer des choses de mes mains » (make things with her hands). Her pay is good and her colleagues are « adorables ».' },
          { n: 9, lvl: 'B1', q: 'Qu’est-ce que Julien propose à Samira ?',
            o: ['De lui prêter de l’argent.', 'De l’accompagner à ses cours.', 'De conduire son fils à l’école.', 'De garder son fils le soir.'], a: 'C',
            why: '« L’école est sur mon chemin. Je peux le déposer avec ma fille. » Money is not a problem because she has savings (« des économies »).' }
        ] },
      { id: 'co08', title: 'Document 8', type: 'Announcements', acc: 'CA', read: 12, answer: 10,
        intro: 'An announcement in a museum.',
        script: [['F', 'Annonce', "Votre attention, s'il vous plaît. Ceci est un exercice. Nous demandons à tous les visiteurs de quitter le musée par la sortie la plus proche, sans passer par le vestiaire. N'utilisez pas les ascenseurs. Si vous avez besoin d'aide, parlez à un gardien. Rassemblez-vous sur la place, devant le musée. La visite reprendra dans une quinzaine de minutes."]],
        items: [
          { n: 10, lvl: 'B1', q: 'Que doivent faire les visiteurs pendant l’exercice ?',
            o: ['Aller chercher leur manteau.', 'Descendre par l’ascenseur.', 'Continuer leur visite.', 'Attendre à l’extérieur.'], a: 'D',
            why: 'Visitors must leave and gather « sur la place, devant le musée » for about fifteen minutes. They go out « sans passer par le vestiaire » (cloakroom), and the lifts are not allowed.' }
        ] },
      { id: 'co09', title: 'Document 9', type: 'News report', acc: 'CA', read: 20, answer: 15,
        intro: 'A radio news report.',
        script: [['M', 'Journaliste', "À la résidence du Vieux-Verger, cinq étudiants partagent le quotidien de soixante personnes âgées. Leur loyer est presque symbolique. En échange, ils passent trente heures par mois avec leurs voisins. Ils ne remplacent ni les infirmières ni les cuisiniers : on leur demande simplement d'être là, pour une partie de cartes ou une promenade. La directrice, Suzanne Leblanc, s'attendait à des plaintes à cause du bruit. C'est l'inverse qui s'est produit : quand les étudiants partent en vacances, c'est le silence qui dérange. Et l'aide ne va pas que dans un sens. Pendant les examens, une ancienne professeure de chimie, quatre-vingt-sept ans, reçoit les étudiants au salon, crayon à la main. Je croyais avoir fini de servir à quelque chose, confie-t-elle ; maintenant, j'ai même des élèves en retard."]],
        items: [
          { n: 11, lvl: 'B2', q: 'Que demande-t-on aux étudiants en échange d’un petit loyer ?',
            o: ['D’assister les infirmières.', 'De tenir compagnie aux résidents.', 'D’aider à préparer les repas.', 'De respecter le silence le soir.'], a: 'B',
            why: 'They are asked « simplement d’être là », for a game of cards or a walk. They « ne remplacent ni les infirmières ni les cuisiniers », and nobody complains about the noise.' },
          { n: 12, lvl: 'B2', q: 'Que veut dire l’ancienne professeure ?',
            o: ['Les étudiants manquent de sérieux.', 'Elle aimerait se reposer davantage.', 'Elle se sent de nouveau utile.', 'Son ancien métier était plus facile.'], a: 'C',
            why: 'She thought she had « fini de servir à quelque chose » (stopped being useful); now she has pupils again. The remark about « des élèves en retard » is a joke, not a complaint.' }
        ] },
      { id: 'co10', title: 'Document 10', type: 'Interview', acc: 'FR', read: 25, answer: 18,
        intro: 'A radio interview with a biologist.',
        script: [
          ['F', 'Journaliste', "Monsieur Keller, on voit de plus en plus de ruches sur les toits de nos villes. C'est une bonne nouvelle pour les abeilles, non ?"],
          ['M', 'Biologiste', "C'est une belle image, en tout cas ! Mais l'abeille à miel est un animal d'élevage. Installer des ruches pour sauver la nature, c'est un peu comme planter du maïs pour sauver la forêt."],
          ['F', 'Journaliste', "Alors, qui faut-il protéger ?"],
          ['M', 'Biologiste', "Les abeilles sauvages. Il en existe des centaines d'espèces, souvent minuscules, qui ne font pas de miel et ne vivent pas dans des ruches. Quand on installe vingt ruches dans un quartier où il y a peu de fleurs, ces abeilles se retrouvent avec des milliers d'invitées à leur table."],
          ['F', 'Journaliste', "Vous voulez donc interdire les ruches en ville ?"],
          ['M', 'Biologiste', "Je n'irais pas jusque-là. Une ruche bien tenue, dans un parc fleuri, ne dérange personne, et les enfants l'adorent. Je dis seulement qu'il faut préparer le repas avant d'inviter tout le monde : davantage de fleurs de la région, moins de gazon tondu, quelques coins de terre nue. Ça fait de moins belles photos qu'une ruche sur un toit, mais c'est ce qui marche."]],
        items: [
          { n: 13, lvl: 'B2', q: 'Que pense le biologiste des ruches installées pour protéger la nature ?',
            o: ['Elles ne règlent pas le vrai problème.', 'Elles sont dangereuses pour les habitants.', 'Elles devraient être plus nombreuses en ville.', 'Elles donnent un miel de mauvaise qualité.'], a: 'A',
            why: 'He compares it to « planter du maïs pour sauver la forêt »: a farm animal does not help wild nature. It is only « une belle image ».' },
          { n: 14, lvl: 'B2', q: 'Selon lui, pourquoi les ruches peuvent-elles nuire aux abeilles sauvages ?',
            o: ['On détruit leur nid pour les installer.', 'Les abeilles à miel les attaquent.', 'Elles les chassent des toits où elles vivent.', 'Elles réduisent leur nourriture.'], a: 'D',
            why: 'Where there are « peu de fleurs », the wild bees suddenly have « des milliers d’invitées à leur table »: they must share the little food there is. He does not mention attacks or destroyed nests.' },
          { n: 15, lvl: 'B2', q: 'Que recommande-t-il aux villes ?',
            o: ['De s’occuper d’abord des fleurs et du sol.', 'D’interdire les ruches dans les parcs.', 'De placer toutes les ruches sur les toits.', 'De tondre plus souvent les pelouses.'], a: 'A',
            why: '« Préparer le repas avant d’inviter tout le monde » means more local flowers and « quelques coins de terre nue » before more hives. A ban goes too far (« je n’irais pas jusque-là »), and he wants less mown grass.' }
        ] }
    ]
  },

  ce: {
    time: 1500,
    docs: [
      { title: 'Document 1', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">RÉFRIGÉRATEUR DU PERSONNEL</p><p>Notre équipe d’entretien videra et nettoiera le réfrigérateur ce vendredi, à 16 h.</p><p>Vous voulez garder quelque chose ? Écrivez votre nom dessus. Tout le reste sera jeté.</p><p>Merci de votre collaboration.<br>La direction</p></div>',
        items: [
          { n: 1, lvl: 'A2', q: 'Que doivent faire les employés qui veulent garder leurs aliments ?',
            o: ['Nettoyer le réfrigérateur.', 'Y inscrire leur nom.', 'Les mettre dans un sac.', 'Prévenir la direction.'], a: 'B',
            why: '« Vous voulez garder quelque chose ? Écrivez votre nom dessus. » The cleaning is done by « notre équipe d’entretien », not by the staff who use the fridge.' }
        ] },
      { title: 'Document 2', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">COVOITURAGE OTTAWA – QUÉBEC</p><p>Départ chaque vendredi à 17 h. Trajet direct, sans arrêt. J’ai trois places libres, à 30 $ chacune, mais peu d’espace pour les bagages.</p><p>Fatima, 555-0196</p></div>',
        items: [
          { n: 2, lvl: 'A2', q: 'Qui peut voyager avec Fatima ?',
            o: ['Un groupe de quatre amis.', 'Une femme qui s’arrête à Montréal.', 'Un homme qui a trois grosses valises.', 'Un étudiant qui a un petit sac à dos.'], a: 'D',
            why: 'She has « peu d’espace pour les bagages », so a small bag is fine. There are only three seats, and the trip is « direct, sans arrêt ».' }
        ] },
      { title: 'Document 3', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">COLLÈGE DU LITTORAL – PORTES OUVERTES</p><p><b>Samedi 8 novembre</b></p><p>10 h : présentation des programmes<br>11 h : visite des laboratoires (sur inscription)<br>13 h : discussion avec des étudiants<br>14 h : atelier « Bien remplir sa demande d’admission »</p><p>Toutes les activités sont gratuites et ouvertes aux parents.</p></div>',
        items: [
          { n: 3, lvl: 'A2', q: 'Vous voulez de l’aide pour vous inscrire au collège. À quelle heure devez-vous venir ?',
            o: ['À 14 h.', 'À 10 h.', 'À 11 h.', 'À 13 h.'], a: 'A',
            why: 'The 2 p.m. workshop is called « Bien remplir sa demande d’admission » (how to fill in your application). At 11 a.m. « sur inscription » means you must sign up for the visit.' }
        ] },
      { title: 'Document 4', type: 'Notices and short texts',
        html: '<div class="pm-notice pm-sms"><p class="pm-nh">Message texte</p><p>Coucou Mehdi ! Je suis à l’épicerie, mais ma liste est restée sur la table de la cuisine. Tu peux m’en envoyer une photo ? J’ai déjà pris le lait. Merci !<br>Anita</p></div>',
        items: [
          { n: 4, lvl: 'A2', q: 'Que demande Anita à Mehdi ?',
            o: ['De la rejoindre à l’épicerie.', 'D’acheter du lait.', 'De lui montrer sa liste de courses.', 'De ranger la cuisine.'], a: 'C',
            why: 'Her list « est restée sur la table de la cuisine », so she asks for « une photo » of it. She has already taken the milk.' }
        ] },
      { title: 'Document 5', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">CAMPING DU LAC BLEU – RÈGLEMENT</p><ul><li>Silence demandé de 22 h à 7 h.</li><li>Il est interdit de brûler des déchets.</li><li>La nuit, la nourriture attire les animaux : laissez-la dans votre voiture.</li></ul></div>',
        items: [
          { n: 5, lvl: 'A2', q: 'Que doivent faire les campeurs avant de se coucher ?',
            o: ['Brûler leurs déchets.', 'Déplacer leur voiture.', 'Nourrir les animaux.', 'Mettre leur nourriture à l’abri.'], a: 'D',
            why: 'At night food must stay « dans votre voiture », because it « attire les animaux » (attracts animals). Burning rubbish is « interdit ».' }
        ] },
      { title: 'Document 6', type: 'Emails',
        html: '<div class="pm-mail"><p class="pm-mh"><b>De :</b> Rachel Thibault, Festival des Rives<br><b>À :</b> Équipe des bénévoles<br><b>Objet :</b> Votre horaire et notre rencontre du 8 juillet</p><p>Bonjour à toutes et à tous,</p><p>Le festival commence dans deux semaines, et vous êtes 75 à avoir accepté de nous aider. Merci !</p><p>Vous trouverez votre horaire en pièce jointe. Si une date ne vous convient pas, cherchez un autre bénévole avec qui échanger, puis envoyez-moi vos deux noms. S’il vous plaît, ne modifiez pas le document vous-même.</p><p>Notre rencontre de préparation aura lieu le mardi 8 juillet, à 18 h 30, au centre culturel. Vous y recevrez votre carte de bénévole, qui donne accès à tous les spectacles. Même si vous connaissez bien le festival, votre présence est importante : cette année, l’entrée du site et les consignes de sécurité ne sont plus les mêmes.</p><p>Les repas sont offerts pendant vos heures de service. Comme il sera difficile de se garer, venez plutôt à vélo ou en autobus.</p><p>À très bientôt,</p><p>Rachel Thibault</p></div>',
        items: [
          { n: 6, lvl: 'B1', q: 'À qui ce courriel s’adresse-t-il ?',
            o: ['À des artistes invités au festival.', 'À des gens qui cherchent un emploi d’été.', 'À des bénévoles déjà inscrits.', 'À des employés du centre culturel.'], a: 'C',
            why: 'The readers are « 75 à avoir accepté de nous aider » and already receive their timetable. The word « bénévole » (volunteer) rules out artists and paid staff.' },
          { n: 7, lvl: 'B1', q: 'Que doit faire une personne qui n’est pas libre à l’une des dates de son horaire ?',
            o: ['Trouver quelqu’un pour la remplacer.', 'Corriger l’horaire en pièce jointe.', 'Attendre la rencontre du 8 juillet.', 'Téléphoner au centre culturel.'], a: 'A',
            why: '« Cherchez un autre bénévole avec qui échanger », then send Rachel both names. She asks people not to change the document themselves.' },
          { n: 8, lvl: 'B1', q: 'Pourquoi les anciens bénévoles doivent-ils aussi venir à la rencontre ?',
            o: ['Pour accueillir les nouveaux.', 'Parce que des choses ont changé.', 'Parce qu’un repas leur sera offert.', 'Pour choisir leurs spectacles.'], a: 'B',
            why: 'This year the entrance and the safety rules « ne sont plus les mêmes » (are no longer the same). The free meals are for their working hours at the festival.' }
        ] },
      { title: 'Document 7', type: 'Practical information',
        html: '<div class="pm-mail"><p class="pm-nh">Besoin d’aide pour votre déclaration de revenus ?</p><p>En mars et en avril, les bénévoles de la Maison Entraide remplissent gratuitement la déclaration des personnes qui ont un petit budget : moins de 35 000 $ par an pour une personne seule et moins de 50 000 $ pour une famille. Le service n’est pas offert aux travailleurs autonomes.</p><p>Prenez rendez-vous par téléphone. Le jour venu, apportez tous vos documents : s’il en manque un, nous devrons vous donner un nouveau rendez-vous.</p><p>Vous pouvez rester avec nous pendant que nous remplissons la déclaration, ou nous laisser vos papiers et revenir signer deux jours plus tard.</p></div>',
        items: [
          { n: 9, lvl: 'B1', q: 'Qui peut profiter de ce service ?',
            o: ['Une employée seule qui gagne 28 000 $ par an.', 'Un travailleur autonome qui gagne 20 000 $ par an.', 'Une famille qui gagne 65 000 $ par an.', 'Une petite entreprise qui a peu de moyens.'], a: 'A',
            why: 'For one person the limit is « moins de 35 000 $ par an », so 28 000 $ is fine. Self-employed people (« travailleurs autonomes ») are excluded, and 65 000 $ is too much for a family.' },
          { n: 10, lvl: 'B1', q: 'Que se passe-t-il si une personne oublie un document ?',
            o: ['Elle doit payer le service.', 'Elle peut l’envoyer plus tard par la poste.', 'Elle signe quand même sa déclaration.', 'Elle doit revenir un autre jour.'], a: 'D',
            why: '« S’il en manque un, nous devrons vous donner un nouveau rendez-vous. » The service stays free, and sending documents by post is not mentioned.' }
        ] },
      { title: 'Document 8', type: 'Article',
        html: '<h4 class="pm-at">Une école sans notes, est-ce bien sérieux ?</h4><p>À l’école secondaire des Quatre-Vents, les bulletins ne contiennent plus aucun chiffre. Depuis deux ans, les enseignants décrivent en quelques phrases ce que l’élève sait faire et ce qu’il doit encore travailler. Les notes ne reviennent qu’en dernière année, parce que les collèges les exigent.</p><p>Au départ, l’équipe voulait surtout réduire le stress. Le changement le plus net est venu d’ailleurs. « Avant, mes élèves regardaient leur note et rangeaient leur copie, raconte Thomas Leduc, professeur de sciences. Maintenant qu’il n’y a plus de note, ils me demandent ce que je voulais dire dans la marge. »</p><p>Du côté des parents, l’enthousiasme est plus mesuré. Certains ont l’impression de naviguer sans carte : leur enfant est-il en avance, en retard ? Pour les rassurer, l’école organise trois rencontres par an, ce qui demande beaucoup de temps aux enseignants.</p><p>La directrice, Josiane Caron, refuse d’ailleurs de présenter son école comme un modèle. « Supprimer les notes, n’importe qui peut le faire en une matinée, dit-elle. Les remplacer par quelque chose d’utile, voilà ce qui prend des années. »</p>',
        items: [
          { n: 11, lvl: 'B2', q: 'Quel changement le professeur de sciences a-t-il remarqué ?',
            o: ['Les élèves ont de meilleurs résultats aux examens.', 'Les élèves discutent moins de leurs copies.', 'Les élèves s’intéressent davantage à ses commentaires.', 'Les élèves sont plus détendus dans sa classe.'], a: 'C',
            why: 'Before, pupils looked at the mark and put the paper away; now « ils me demandent ce que je voulais dire dans la marge » (his notes in the margin). Less stress was the team’s first aim, not what he describes.' },
          { n: 12, lvl: 'B2', q: 'Qu’est-ce qui gêne certains parents ?',
            o: ['Le nombre de rencontres à l’école.', 'Le manque de repères.', 'La sévérité des enseignants.', 'Le retour des notes en dernière année.'], a: 'B',
            why: 'They feel they are « naviguer sans carte » (sailing without a map): they cannot tell if their child is ahead or behind. The meetings were created « pour les rassurer ».' },
          { n: 13, lvl: 'B2', q: 'Que veut dire la directrice ?',
            o: ['Les autres écoles devraient suivre son exemple.', 'Il serait plus simple de revenir aux notes.', 'Le projet a été préparé trop rapidement.', 'Le vrai défi est de bien remplacer les notes.'], a: 'D',
            why: 'Removing marks takes « une matinée »; replacing them « par quelque chose d’utile » takes years. She « refuse… de présenter son école comme un modèle », so A is wrong.' }
        ] },
      { title: 'Document 9', type: 'Opinion text',
        html: '<h4 class="pm-at">Lettre d’opinion – Cinq étoiles, et alors ?</h4><p>Pendant des années, je n’ai pas mangé une seule soupe sans consulter les avis en ligne. Quatre étoiles et demie ? J’entrais. Trois étoiles ? Je passais mon chemin, affamé mais prudent. J’appelais cela être un consommateur averti.</p><p>Puis, l’été dernier, en vacances, mon téléphone m’a lâché. J’ai poussé au hasard la porte d’un petit restaurant aux rideaux fanés. J’y ai mangé le meilleur poisson de ma vie. De retour à l’hôtel, j’ai vérifié : deux étoiles et demie. Un client se plaignait de la couleur des chaises, un autre de la pluie.</p><p>Je ne prétends pas que tous les avis mentent ; pour choisir un plombier, je les lis encore. Mais à force de ne fréquenter que les endroits approuvés par les autres, nous finirons tous dans la même salle, devant la même assiette. Une mauvaise surprise de temps en temps me semble un prix raisonnable pour en avoir de bonnes.</p><p><i>Marc-André Savoie, Gatineau</i></p>',
        items: [
          { n: 14, lvl: 'B2', q: 'Pourquoi l’auteur parle-t-il des chaises et de la pluie ?',
            o: ['Pour montrer que certains avis portent sur des détails.', 'Pour expliquer pourquoi le restaurant était vide.', 'Pour prouver que les avis négatifs sont inventés.', 'Pour conseiller au restaurant de faire des travaux.'], a: 'A',
            why: 'The food was « le meilleur poisson de ma vie », but people gave a low score because of the chairs or the weather. He says clearly that he does not think « que tous les avis mentent ».' },
          { n: 15, lvl: 'B2', q: 'Que pense l’auteur aujourd’hui ?',
            o: ['Il ne faut plus jamais lire les avis en ligne.', 'Les petits restaurants sont toujours les meilleurs.', 'Il est bon de laisser une place au hasard.', 'Il vaut mieux comparer avant de choisir un restaurant.'], a: 'C',
            why: '« Une mauvaise surprise de temps en temps » is « un prix raisonnable » for the good ones, so he accepts the risk. He still reads reviews « pour choisir un plombier », so A is wrong.' }
        ] }
    ]
  },

  ee: {
    time: 2700,
    t1: { label: 'Task 1', min: 60, max: 120, mins: 15,
      prompt: '<p>Vous voulez améliorer votre français et vous cherchez une personne avec qui parler une fois par semaine. En échange, vous pouvez l’aider à apprendre une autre langue.</p><p>Écrivez un message sur le site de votre quartier pour :</p><ul><li>vous présenter ;</li><li>expliquer ce que vous cherchez et ce que vous proposez ;</li><li>donner les informations utiles (jours, lieu de rencontre, comment vous joindre).</li></ul><p><b>60 à 120 mots.</b></p>',
      matches: 'Closest to TCF Canada Writing Task 1 (a practical message of 60 to 120 words). TEF Canada’s first writing task is different: there you continue a short news story.' },
    t2: { label: 'Task 2', min: 120, max: 180, mins: 30,
      prompt: '<p>Dans votre région, une association de commerçants demande que tous les magasins soient fermés le dimanche. Une radio locale invite ses auditeurs à réagir sur son site.</p><p>Écrivez un texte pour donner votre opinion sur cette proposition. Présentez au moins deux arguments précis et illustrez-les par des exemples.</p><p><b>120 à 180 mots.</b></p>',
      matches: 'Like TCF Canada Writing Task 3 and TEF Canada Writing Section B, you take a position and argue for it. TEF Canada Section B asks for a longer text than this.' }
  },

  eo: {
    t1: { label: 'Task 1', title: 'Obtenir des informations', prep: 60, speak: 180,
      card: '<p class="pm-nh">DÉCOUVREZ LA RÉGION À VÉLO ÉLECTRIQUE</p><p>Les Roues du Fleuve</p><p>Location à l’heure, à la journée ou à la semaine<br>Casques fournis – visites guidées sur demande</p><p><b>Réservez dès maintenant !</b></p>',
      task: 'Vous avez vu cette annonce et vous êtes intéressé(e). Vous téléphonez au magasin pour obtenir des informations. Posez une dizaine de questions (prix, horaires, modèles, batterie, itinéraires, assurance, réservation…).',
      help: 'Role-play. In the real exam the examiner answers each question. Here, ask your questions one after another, imagine the answers, and keep the conversation natural: greet, explain why you are calling, use « vous », and thank the person at the end. Aim for 8 to 10 different questions.',
      open: "Les Roues du Fleuve, bonjour ! En quoi puis-je vous aider ?",
      matches: 'Matches TEF Canada Speaking Section A (obtenir des informations) and TCF Canada Speaking Task 2 (exercice en interaction).' },
    t2: { label: 'Task 2', title: 'Donner son opinion et la défendre', prep: 60, speak: 150, reply: 90,
      topic: '« Voyager seul est la meilleure façon de découvrir un pays. »',
      task: 'Êtes-vous d’accord ? Donnez votre opinion et défendez-la avec des arguments et des exemples.',
      help: 'Speak for up to 2½ minutes. The examiner will then challenge you, and you have up to 1½ minutes to defend your view.',
      open: "Je vous écoute. Quel est votre avis ?",
      push: "J'entends vos raisons, mais beaucoup de gens feraient le choix inverse. Que leur répondriez-vous ? Donnez-moi un exemple concret.",
      matches: 'Matches TCF Canada Speaking Task 3 (exprimer un point de vue) and TEF Canada Speaking Section B (convaincre).' }
  }
};
