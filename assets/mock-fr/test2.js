/* PrepEve French practice test 2 (TEF Canada / TCF Canada style). Original content written for PrepEve.
   All people, places, companies and figures are fictional.
   Listening scripts are data: each line is [voice, speaker, text], voice F = female, M = male.
   Recorded audio: set `audio` to a folder (for example '/assets/mock-fr/audio/test2/') holding
   co-intro.mp3 and one file per recording named after its id (co01.mp3 ... co10.mp3, each including
   the "Document N" announcement). Any file that is missing falls back to browser speech. */
window.PE_TEST = {
  id: 'fr2',
  title: 'French Practice Test 2 (TEF & TCF Canada)',
  audio: '/assets/mock-fr/audio/t2/',

  co: {
    intro: "Épreuve de compréhension orale. Vous allez entendre dix documents. Chaque document est diffusé une seule fois. Lisez les questions, écoutez le document, puis choisissez la bonne réponse.",
    clips: [
      { id: 'co01', title: 'Document 1', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A voicemail message.',
        script: [['F', 'Employée', "Bonjour, monsieur Nguyen. Ici le garage Beaulieu. Votre voiture est prête. Nous avons changé les freins ; vos pneus, eux, sont encore bons. Merci de passer prendre la voiture aujourd'hui, avant dix-huit heures, car nous serons fermés samedi et dimanche. Pas besoin de nous rappeler. À tout à l'heure !"]],
        items: [
          { n: 1, lvl: 'A2', q: 'Que doit faire monsieur Nguyen ?',
            o: ['Acheter des pneus neufs.', 'Aller chercher sa voiture aujourd’hui.', 'Rappeler le garage avant dix-huit heures.', 'Apporter sa voiture au garage samedi.'], a: 'B',
            why: 'The car is ready and she says « merci de passer prendre la voiture aujourd’hui ». The tyres are « encore bons », he does not need to call back, and the garage is closed on Saturday.' }
        ] },
      { id: 'co02', title: 'Document 2', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'An announcement in a train station.',
        script: [['M', 'Annonce', "Votre attention, s'il vous plaît. Le train de quatorze heures vingt à destination de Québec partira de la voie sept, et non de la voie trois. L'heure de départ ne change pas. Vos billets restent valables. Merci."]],
        items: [
          { n: 2, lvl: 'A2', q: 'Que doivent faire les voyageurs pour Québec ?',
            o: ['Attendre le train suivant pour Québec.', 'Échanger leur billet au guichet.', 'Se rendre sur la voie trois.', 'Prendre leur train sur un autre quai.'], a: 'D',
            why: 'The train leaves « de la voie sept, et non de la voie trois », so passengers must go to a different platform. The time is the same and the tickets « restent valables ».' }
        ] },
      { id: 'co03', title: 'Document 3', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'Two friends talk.',
        script: [
          ['M', 'Ami', "Qu'est-ce qu'on offre à Léa pour son anniversaire ? Un livre ?"],
          ['F', 'Amie', "Elle en a déjà beaucoup. Et un bijou, c'est trop cher. Elle adore les plantes : on pourrait lui en acheter une."],
          ['M', 'Ami', "Bonne idée ! Et sa sœur s'occupe du gâteau."]],
        items: [
          { n: 3, lvl: 'A2', q: 'Qu’est-ce que les deux amis vont offrir à Léa ?',
            o: ['Une plante.', 'Un livre.', 'Un bijou.', 'Un gâteau.'], a: 'A',
            why: 'Léa loves plants: « on pourrait lui en acheter une » (en = a plant), and he answers « Bonne idée ! ». The cake is her sister’s job.' }
        ] },
      { id: 'co04', title: 'Document 4', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'An advertisement on the radio.',
        script: [['F', 'Présentatrice', "Ce samedi, venez fêter l'hiver au parc des Cèdres, à Sudbury ! Au programme : glissades, sculptures de glace et chocolat chaud, de dix heures à seize heures. L'entrée est gratuite pour les moins de douze ans. Pour les adultes, le billet coûte huit dollars, sur place ou en ligne. Habillez-vous chaudement !"]],
        items: [
          { n: 4, lvl: 'A2', q: 'Qui peut entrer sans payer ?',
            o: ['Tous les visiteurs.', 'Les adultes qui réservent en ligne.', 'Les enfants de moins de douze ans.', 'Les habitants de Sudbury.'], a: 'C',
            why: '« L’entrée est gratuite pour les moins de douze ans. » Adults pay eight dollars, « sur place ou en ligne », so booking online is not free.' }
        ] },
      { id: 'co05', title: 'Document 5', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A voicemail from a mother to her son.',
        script: [['F', 'Mère', "Salut Daniel, c'est maman. Je suis encore au travail, je rentrerai vers dix-neuf heures. J'ai acheté le pain ce matin, et ta sœur rentre en bus avec une amie. Laisse la vaisselle, je la ferai ce soir. Mais s'il te plaît, sors le chien dès que tu arrives. Merci !"]],
        items: [
          { n: 5, lvl: 'A2', q: 'Que demande la mère à Daniel ?',
            o: ['De promener le chien.', 'D’acheter du pain.', 'De faire la vaisselle.', 'D’aller chercher sa sœur.'], a: 'A',
            why: '« Sors le chien dès que tu arrives » means take the dog out for a walk. The bread is already bought, his sister is coming home by bus, and she will wash the dishes herself.' }
        ] },
      { id: 'co06', title: 'Document 6', type: 'Conversations', acc: 'CA', read: 15, answer: 12,
        intro: 'A phone call to a restaurant.',
        script: [
          ['F', 'Employée', "Restaurant Le Vieux Moulin, bonsoir."],
          ['M', 'Client', "Bonsoir. J'aimerais réserver une table pour douze personnes, samedi soir. On fête la retraite de ma mère."],
          ['F', 'Employée', "Samedi, à dix-neuf heures, nous sommes complets. Mais il me reste de la place à dix-sept heures trente ou à vingt heures trente."],
          ['M', 'Client', "Vingt heures trente, c'est trop tard pour les petits. Disons dix-sept heures trente."],
          ['F', 'Employée', "Très bien. Pour les groupes, nous proposons un menu à trente-cinq dollars par personne, boissons non comprises."],
          ['M', 'Client', "Ça me va. Par contre, deux de mes invités sont végétariens."],
          ['F', 'Employée', "Aucun problème, notre chef s'en occupera. Je vous demande seulement de nous dire, avant jeudi midi, combien vous serez exactement."],
          ['M', 'Client', "D'accord. Est-ce que je dois verser un acompte ?"],
          ['F', 'Employée', "Non, vous réglerez tout sur place. À samedi !"]],
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi le client choisit-il dix-sept heures trente ?',
            o: ['Parce que le menu coûte moins cher à cette heure-là.', 'Parce que sa mère préfère manger tôt.', 'Parce que le restaurant ferme à dix-neuf heures.', 'Parce qu’il y aura des enfants dans le groupe.'], a: 'D',
            why: 'He says 8:30 p.m. is « trop tard pour les petits » (the little ones). At 7 p.m. the restaurant is full, not closed, and the price does not depend on the time.' },
          { n: 7, lvl: 'B1', q: 'Que doit faire le client avant jeudi midi ?',
            o: ['Verser un acompte.', 'Confirmer le nombre d’invités.', 'Choisir les plats végétariens.', 'Commander les boissons.'], a: 'B',
            why: 'She asks him to say « avant jeudi midi, combien vous serez exactement ». No deposit is needed (« vous réglerez tout sur place ») and the chef will take care of the vegetarian guests.' }
        ] },
      { id: 'co07', title: 'Document 7', type: 'Conversations', acc: 'FR', read: 15, answer: 12,
        intro: 'A couple talk about their holidays.',
        script: [
          ['F', 'Julie', "Sami, il faut qu'on décide pour les vacances chez mes parents. On y va en voiture, comme d'habitude ?"],
          ['M', 'Sami', "Franchement, huit heures de route avec les enfants, je n'en peux plus ! J'ai regardé les trains. C'est un peu plus long, mais on pourrait lire, jouer aux cartes et même dormir."],
          ['F', 'Julie', "Et ça coûte combien ?"],
          ['M', 'Sami', "À peu près la même chose que l'essence. Ton père ne conduit presque plus : il pourrait nous prêter sa voiture sur place."],
          ['F', 'Julie', "Bonne idée. Je l'appelle ce soir pour lui poser la question. S'il est d'accord, tu achèteras les billets demain."],
          ['M', 'Sami', "Ça marche !"]],
        items: [
          { n: 8, lvl: 'B1', q: 'Pourquoi Sami préfère-t-il prendre le train ?',
            o: ['Parce que c’est plus rapide que la voiture.', 'Parce que les billets sont moins chers que l’essence.', 'Parce que le voyage sera plus reposant.', 'Parce que leur voiture est en panne.'], a: 'C',
            why: 'He is tired of eight hours of driving (« je n’en peux plus »); on the train they could read, play cards « et même dormir ». The train is « un peu plus long » and costs about the same.' },
          { n: 9, lvl: 'B1', q: 'Que va faire Julie ce soir ?',
            o: ['Acheter les billets de train.', 'Téléphoner à son père.', 'Louer une voiture.', 'Comparer les prix.'], a: 'B',
            why: 'She will call her father to ask if they can borrow his car: « Je l’appelle ce soir pour lui poser la question. » Sami will buy the tickets tomorrow, if her father agrees.' }
        ] },
      { id: 'co08', title: 'Document 8', type: 'Announcements', acc: 'CA', read: 12, answer: 10,
        intro: 'An announcement at a ski centre.',
        script: [['M', 'Annonce', "Avis aux skieurs. En raison de vents forts, la remontée mécanique qui mène au sommet est arrêtée au moins jusqu'à midi. Les pistes du bas de la montagne restent ouvertes, tout comme l'école de ski. Les personnes qui préfèrent repartir peuvent échanger leur billet, à l'accueil, contre un billet valable un autre jour. Aucun remboursement ne sera accordé."]],
        items: [
          { n: 10, lvl: 'B1', q: 'Que peuvent faire les skieurs qui ne veulent pas rester ?',
            o: ['Revenir un autre jour sans payer de nouveau.', 'Se faire rembourser leur billet à l’accueil.', 'Suivre un cours gratuit à l’école de ski.', 'Rejoindre le sommet par une autre remontée.'], a: 'A',
            why: 'They can exchange their ticket « contre un billet valable un autre jour ». The announcement rules out refunds: « Aucun remboursement ne sera accordé. »' }
        ] },
      { id: 'co09', title: 'Document 9', type: 'News report', acc: 'CA', read: 20, answer: 15,
        intro: 'A radio news report.',
        script: [['M', 'Journaliste', "Un grille-pain qui ne chauffe plus, une lampe cassée, un manteau déchiré : autrefois, on les jetait. Depuis deux ans, à Rivière-Blanche, on les apporte au café-réparation, organisé un samedi par mois à la bibliothèque. Ici, pas question de déposer son objet au comptoir et de repasser une heure plus tard : on s'assoit à côté d'un bénévole, on tient le tournevis et on apprend. Au début, les gens viennent pour économiser, constate la responsable, Fatou Diallo. Puis beaucoup reviennent sans rien à réparer, simplement parce qu'ils ont fait connaissance avec leurs voisins autour d'une table. Et quand un appareil est vraiment mort ? Ce n'est pas un échec, dit-elle : celui qui a ouvert une machine une fois ne fait plus ses achats de la même façon."]],
        items: [
          { n: 11, lvl: 'B2', q: 'Comment fonctionne le café-réparation de Rivière-Blanche ?',
            o: ['On y dépose son objet et on revient le chercher plus tard.', 'On y achète à petit prix des appareils réparés.', 'On y échange un objet cassé contre un autre.', 'On y répare soi-même son objet avec l’aide d’un bénévole.'], a: 'D',
            why: 'Leaving the object is ruled out (« pas question de déposer son objet »). You sit next to a volunteer, « on tient le tournevis et on apprend »: you do the repair yourself, with help.' },
          { n: 12, lvl: 'B2', q: 'Selon la responsable, pourquoi beaucoup de participants reviennent-ils ?',
            o: ['Pour retrouver des gens du quartier.', 'Pour continuer à faire des économies.', 'Pour faire réparer le même objet.', 'Pour devenir bénévoles à leur tour.'], a: 'A',
            why: 'Saving money is why people come « au début ». Many come back « sans rien à réparer », because they got to know « leurs voisins autour d’une table ».' }
        ] },
      { id: 'co10', title: 'Document 10', type: 'Interview', acc: 'FR', read: 25, answer: 18,
        intro: 'A radio interview with a sleep doctor.',
        script: [
          ['M', 'Journaliste', "Docteure Haddad, beaucoup de gens dorment peu pendant la semaine et se rattrapent le week-end. Est-ce une bonne solution ?"],
          ['F', 'Médecin', "C'est mieux que rien, mais on ne rembourse jamais tout à fait sa dette de sommeil. Et surtout, en se levant à midi le dimanche, on dérègle son horloge interne. Résultat : le soir, impossible de s'endormir, et le réveil du lundi est encore plus pénible."],
          ['M', 'Journaliste', "Et les montres qui notent la qualité de nos nuits ?"],
          ['F', 'Médecin', "Elles ont un mérite : elles rappellent que le sommeil compte. Mais leurs mesures restent approximatives. Je reçois des patients qui se réveillent en pleine forme, puis se mettent à douter parce que leur montre leur a donné une mauvaise note. À force d'y penser, ils finissent par mal dormir pour de bon. À ceux-là, je dis de ranger la montre dans un tiroir."],
          ['M', 'Journaliste', "S'il ne fallait retenir qu'un seul conseil ?"],
          ['F', 'Médecin', "On me parle toujours de l'heure du coucher. Moi, je commencerais par celle du lever : la même tous les jours, même après une mauvaise nuit. La tisane, la chambre fraîche, le livre à la place de l'écran, tout cela vient ensuite."]],
        items: [
          { n: 13, lvl: 'B2', q: 'Selon l’experte, que se passe-t-il quand on se lève très tard le dimanche ?',
            o: ['On efface la fatigue de la semaine.', 'On s’endort plus facilement le soir.', 'On rend le début de la semaine plus difficile.', 'On retrouve son rythme naturel.'], a: 'C',
            why: 'Getting up at noon upsets the body clock (« on dérègle son horloge interne »), so « le réveil du lundi est encore plus pénible ». The sleep debt is never fully paid back, so A is wrong.' },
          { n: 14, lvl: 'B2', q: 'Pourquoi conseille-t-elle à certains patients de ranger leur montre ?',
            o: ['Parce qu’elle les réveille pendant la nuit.', 'Parce qu’ils la regardent au lieu de lire.', 'Parce qu’elle leur donne de trop bonnes notes.', 'Parce qu’elle les inquiète sans raison.'], a: 'D',
            why: 'They wake up « en pleine forme », then « se mettent à douter » because of a bad score, and in the end they really do sleep badly. The watch creates the worry.' },
          { n: 15, lvl: 'B2', q: 'Quelle habitude lui paraît la plus importante ?',
            o: ['Se coucher tôt tous les soirs.', 'Se lever chaque jour à la même heure.', 'Lire un livre plutôt que de regarder un écran.', 'Dormir dans une chambre fraîche.'], a: 'B',
            why: 'She would start with the time you get up (« celle du lever »): « la même tous les jours ». The cool bedroom and the book are less important (« tout cela vient ensuite »), and people talk too much about bedtime.' }
        ] }
    ]
  },

  ce: {
    time: 1500,
    docs: [
      { title: 'Document 1', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">AVIS DE DÉNEIGEMENT</p><p>Ce soir, à partir de 19 h, le stationnement sera interdit des deux côtés de la rue des Pins. Les véhicules encore présents seront remorqués.</p><p>Le stationnement de l’école sera ouvert gratuitement toute la nuit.</p><p>Ville de Val-des-Ormes</p></div>',
        items: [
          { n: 1, lvl: 'A2', q: 'Que doivent faire les automobilistes de la rue des Pins ?',
            o: ['Enlever la neige de leur voiture.', 'Payer pour se garer à l’école.', 'Se garer d’un seul côté de la rue.', 'Déplacer leur voiture avant 19 h.'], a: 'D',
            why: 'From 7 p.m. parking is « interdit des deux côtés » and cars still there « seront remorqués » (towed). Parking at the school is free.' }
        ] },
      { title: 'Document 2', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">FAMILLE CHERCHE GARDIEN OU GARDIENNE</p><p>Du lundi au jeudi, de 15 h à 18 h : aller chercher nos enfants à l’école et surveiller leurs devoirs. Pas de repas à préparer. 20 $ l’heure.</p><p>Aïcha : 555-0142</p></div>',
        items: [
          { n: 2, lvl: 'A2', q: 'Que devra faire la personne choisie ?',
            o: ['S’occuper des enfants après l’école.', 'Conduire les enfants à l’école le matin.', 'Préparer le repas des enfants.', 'Garder les enfants le vendredi soir.'], a: 'A',
            why: 'The person works « de 15 h à 18 h »: collect the children from school and watch over their homework. There is « pas de repas à préparer », and Friday is not included.' }
        ] },
      { title: 'Document 3', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">MUSÉE DE L’ESTUAIRE</p><p><b>Tarifs</b></p><p>Adultes : 16 $<br>Étudiants (sur présentation de la carte) : 10 $<br>Enfants de 5 ans et moins : gratuit</p><p>Le premier dimanche du mois, l’entrée est gratuite pour tous.</p><p>Le musée est ouvert de 10 h à 17 h, tous les jours sauf le lundi.</p></div>',
        items: [
          { n: 3, lvl: 'A2', q: 'Une étudiante veut visiter le musée sans payer. Que doit-elle faire ?',
            o: ['Montrer sa carte d’étudiante.', 'Venir un lundi.', 'Choisir le premier dimanche du mois.', 'Arriver après 17 h.'], a: 'C',
            why: '« Le premier dimanche du mois, l’entrée est gratuite pour tous. » With her student card she still pays 10 $, and the museum is closed on Mondays.' }
        ] },
      { title: 'Document 4', type: 'Notices and short texts',
        html: '<div class="pm-notice pm-sms"><p class="pm-nh">Message texte</p><p>Salut Omar ! Merci encore pour hier soir, c’était délicieux. Je crois que j’ai oublié mon écharpe verte chez toi, sur le canapé. Tu peux l’apporter au bureau demain ?<br>Camille</p></div>',
        items: [
          { n: 4, lvl: 'A2', q: 'Que demande Camille à Omar ?',
            o: ['De l’inviter chez lui.', 'De lui rendre son écharpe.', 'De venir la voir ce soir.', 'De lui prêter une écharpe.'], a: 'B',
            why: 'She left her green scarf at his place (« j’ai oublié mon écharpe verte chez toi ») and asks him to bring it to the office tomorrow. The dinner was last night.' }
        ] },
      { title: 'Document 5', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">JARDIN COMMUNAUTAIRE – RÈGLEMENT</p><ul><li>Arrosage permis avant 9 h et après 18 h seulement.</li><li>Les outils sont à la disposition de tous. Rangez-les après usage.</li><li>Les chiens ne sont pas admis.</li></ul></div>',
        items: [
          { n: 5, lvl: 'A2', q: 'Un jardinier arrive à midi. Qu’est-ce qu’il ne peut pas faire ?',
            o: ['Arroser ses légumes.', 'Utiliser les outils.', 'Ranger le matériel.', 'Cueillir ses tomates.'], a: 'A',
            why: 'Watering is allowed « avant 9 h et après 18 h seulement », so not at noon. The tools are « à la disposition de tous » (everyone can use them).' }
        ] },
      { title: 'Document 6', type: 'Emails',
        html: '<div class="pm-mail"><p class="pm-mh"><b>De :</b> Marc-Antoine Lévesque, enseignant<br><b>À :</b> Parents de la classe de 3<sup>e</sup> année<br><b>Objet :</b> Notre journée à la ferme</p><p>Bonjour à tous,</p><p>Le jeudi 22 mai, notre classe visitera la ferme des Trois Collines. Les enfants découvriront le travail des producteurs de lait et participeront à un atelier de fabrication de fromage.</p><p>L’autobus partira de l’école à 8 h 45 précises. Nous serons de retour vers 15 h, avant la fin des cours.</p><p>Chaque enfant doit apporter un repas froid, une bouteille d’eau et des bottes, car le terrain est souvent boueux. Inutile de prévoir de l’argent : l’école paie toute la sortie.</p><p>Il nous manque encore deux parents pour accompagner le groupe. Si vous êtes disponible, répondez à ce courriel avant le 9 mai. Pour les autres, il suffit de signer l’autorisation ci-jointe et de la glisser dans l’agenda de leur enfant.</p><p>Merci de votre collaboration,</p><p>Marc-Antoine Lévesque</p></div>',
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi l’enseignant écrit-il aux parents ?',
            o: ['Pour leur demander de payer une visite.', 'Pour leur annoncer qu’une visite est reportée.', 'Pour leur donner les détails d’une sortie scolaire.', 'Pour les remercier d’avoir accompagné la classe.'], a: 'C',
            why: 'The email gives the date, times, things to bring and the form for the farm visit. Nothing is to be paid (« l’école paie toute la sortie ») and he is still looking for two parents.' },
          { n: 7, lvl: 'B1', q: 'Pourquoi les enfants auront-ils besoin de bottes ?',
            o: ['Parce qu’il pleuvra sans doute ce jour-là.', 'Parce qu’ils iront à la ferme à pied.', 'Parce qu’ils fabriqueront du fromage.', 'Parce que le sol y est rarement sec.'], a: 'D',
            why: '« Car le terrain est souvent boueux »: muddy ground. The email does not give a weather forecast, and the class travels by bus.' },
          { n: 8, lvl: 'B1', q: 'Que doivent faire les parents qui ne peuvent pas accompagner le groupe ?',
            o: ['Répondre au courriel avant le 9 mai.', 'Remettre un document signé à l’école.', 'Préparer un repas pour la classe.', 'Trouver un autre parent disponible.'], a: 'B',
            why: '« Pour les autres, il suffit de signer l’autorisation ci-jointe » and send it in the child’s school diary. Only parents who are free to come must answer before 9 May.' }
        ] },
      { title: 'Document 7', type: 'Practical information',
        html: '<div class="pm-mail"><p class="pm-nh">Un mentor pour réussir votre intégration professionnelle</p><p>Vous avez travaillé à l’étranger et vous cherchez un emploi dans votre domaine ? L’association Tremplin vous met en contact avec une personne qui exerce le même métier que vous dans la région.</p><p>Pendant quatre mois, vous rencontrez votre mentor deux fois par mois, en personne ou par vidéo. Ensemble, vous améliorez votre CV et vous préparez vos entretiens. Attention : le mentor n’est pas un recruteur et ne peut pas vous promettre un poste.</p><p>Le programme est gratuit. Il s’adresse aux personnes qui ont un niveau intermédiaire de français. Avant de vous inscrire, vous devez assister à une séance d’information, offerte le premier mardi du mois.</p></div>',
        items: [
          { n: 9, lvl: 'B1', q: 'Qui sont les mentors du programme ?',
            o: ['Des recruteurs qui proposent des postes aux participants.', 'Des enseignants de français de la région.', 'Des employés de l’association Tremplin.', 'Des gens qui font le même travail que le participant.'], a: 'D',
            why: 'The mentor is « une personne qui exerce le même métier que vous ». The text says clearly « le mentor n’est pas un recruteur ».' },
          { n: 10, lvl: 'B1', q: 'Que faut-il faire avant de s’inscrire ?',
            o: ['Participer à une rencontre d’information.', 'Suivre un cours de français intermédiaire.', 'Payer des frais d’inscription.', 'Envoyer son CV à un mentor.'], a: 'A',
            why: '« Avant de vous inscrire, vous devez assister à une séance d’information. » The programme is free, and you improve your CV later, with the mentor.' }
        ] },
      { title: 'Document 8', type: 'Article',
        html: '<h4 class="pm-at">Caisses libre-service : la fin d’un enthousiasme ?</h4><p>Il y a cinq ans, la chaîne de supermarchés Panier Frais installait des caisses libre-service dans tous ses magasins. L’objectif était clair : réduire les files d’attente et libérer les employés pour d’autres tâches. Cet hiver, la direction a pourtant décidé d’en retirer la moitié.</p><p>Que s’est-il passé ? D’abord, les appareils tombent souvent en panne, et les clients dont le chariot est plein y perdent plus de temps qu’à une caisse ordinaire. Quant aux employés, censés être libérés, ils passent leurs journées à débloquer des écrans et à calmer des clients impatients.</p><p>Tout le monde ne se réjouit pas de ce retour en arrière. Des travailleurs pressés, qui n’achètent qu’un sandwich, regrettent déjà leur caisse rapide. D’autres clients, souvent plus âgés, sont au contraire ravis de retrouver un visage : pour certains, les quelques mots échangés à la caisse sont la seule conversation de la journée.</p><p>Hugo Marceau, spécialiste du commerce, refuse pourtant d’y voir une défaite de la technologie : « Les magasins se sont longtemps demandé ce que la machine pouvait faire. Ils commencent enfin à se demander à qui elle rend service. »</p>',
        items: [
          { n: 11, lvl: 'B2', q: 'Quel effet les caisses libre-service ont-elles eu sur les employés ?',
            o: ['Beaucoup d’entre eux ont perdu leur poste.', 'Ils ont eu plus de temps pour d’autres tâches.', 'Ils ont dû gérer les problèmes causés par les machines.', 'Ils ont été moins souvent en contact avec les clients.'], a: 'C',
            why: 'They were « censés être libérés » (supposed to be freed), but they spend their days « à débloquer des écrans et à calmer des clients impatients ». Option B was only the plan.' },
          { n: 12, lvl: 'B2', q: 'Pourquoi certains clients sont-ils contents du changement ?',
            o: ['Ils attendent moins longtemps avec un petit achat.', 'Ils tiennent au contact humain.', 'Ils profitent de prix plus bas.', 'Ils se méfient des paiements électroniques.'], a: 'B',
            why: 'They are « ravis de retrouver un visage »; for some, the few words at the checkout are « la seule conversation de la journée ». Shoppers with one sandwich are the ones who are unhappy.' },
          { n: 13, lvl: 'B2', q: 'Que veut dire Hugo Marceau ?',
            o: ['Les magasins devraient renoncer aux machines.', 'Les machines finiront par remplacer les employés.', 'Les clients finiront par s’habituer aux nouvelles technologies.', 'Une machine n’a d’intérêt que si elle est utile aux gens.'], a: 'D',
            why: 'Shops used to ask « ce que la machine pouvait faire »; now they ask « à qui elle rend service ». He refuses to call it a defeat for technology, so A is wrong.' }
        ] },
      { title: 'Document 9', type: 'Opinion text',
        html: '<h4 class="pm-at">Lettre d’opinion – Laissez-les s’ennuyer !</h4><p>L’automne dernier, l’agenda de mes deux filles ressemblait à celui d’un chef d’entreprise : piscine le lundi, piano le mercredi, soccer le samedi, sans oublier le club d’échecs. Nous mangions dans la voiture, et j’étais fière de leur offrir toutes ces chances. Puis l’aînée, neuf ans, m’a demandé : « Maman, c’est quand, mon jour de rien ? »</p><p>Sa question m’a fait l’effet d’une douche froide. En janvier, nous n’avons gardé qu’une activité par enfant. Les premiers samedis ont été pénibles ; j’ai entendu « je ne sais pas quoi faire » au moins cent fois. Puis une cabane est apparue dans le salon, suivie d’un journal de quartier entièrement dessiné à la main.</p><p>Certains parents craignent que leurs enfants prennent du retard. Mais dans quelle course ? Je ne demande pas la disparition des cours de piano. Je dis simplement qu’un champ que l’on cultive sans jamais le laisser reposer finit par ne plus rien donner.</p><p><i>Caroline Bouchard, Rimouski</i></p>',
        items: [
          { n: 14, lvl: 'B2', q: 'Quel effet la question de sa fille a-t-elle eu sur l’auteure ?',
            o: ['Elle s’est sentie fière de ses choix.', 'Elle a trouvé sa fille ingrate et paresseuse.', 'Elle a compris que leur rythme de vie était excessif.', 'Elle a cherché une activité plus amusante.'], a: 'C',
            why: 'The question felt like « une douche froide » (a sudden shock), and in January they kept only one activity per child. She was proud (« fière ») before the question, not after it.' },
          { n: 15, lvl: 'B2', q: 'Quelle idée l’auteure défend-elle avec l’image du champ ?',
            o: ['Les enfants ont besoin de temps libre pour être créatifs.', 'Les enfants devraient passer plus de temps dans la nature.', 'Les cours de musique sont inutiles avant un certain âge.', 'Un enfant doit travailler longtemps pour obtenir des résultats.'], a: 'A',
            why: 'A field that never rests « finit par ne plus rien donner »; in the same way, the hut and the newspaper appeared only when the girls had free time. She does not want piano lessons to disappear, so C is wrong.' }
        ] }
    ]
  },

  ee: {
    time: 2700,
    t1: { label: 'Task 1', min: 60, max: 120, mins: 15,
      prompt: '<p>Vous avez passé la fin de semaine dans un hôtel à Québec. De retour chez vous, vous remarquez que vous avez oublié un objet important dans votre chambre.</p><p>Écrivez un courriel à la réception de l’hôtel pour :</p><ul><li>vous présenter et donner les détails de votre séjour ;</li><li>décrire l’objet et dire où vous l’avez probablement laissé ;</li><li>demander comment vous pouvez le récupérer.</li></ul><p><b>60 à 120 mots.</b></p>',
      matches: 'Closest to TCF Canada Writing Task 1 (a practical message of 60 to 120 words). TEF Canada’s first writing task is different: there you continue a short news story.' },
    t2: { label: 'Task 2', min: 120, max: 180, mins: 30,
      prompt: '<p>À partir de l’an prochain, les cafés et les restaurants de votre ville n’auront plus le droit d’utiliser des gobelets et des contenants jetables. Un site d’information local demande l’avis de ses lecteurs.</p><p>Écrivez un texte pour donner votre opinion sur cette décision. Présentez au moins deux arguments précis et illustrez-les par des exemples.</p><p><b>120 à 180 mots.</b></p>',
      matches: 'Like TCF Canada Writing Task 3 and TEF Canada Writing Section B, you take a position and argue for it. TEF Canada Section B asks for a longer text than this.' }
  },

  eo: {
    t1: { label: 'Task 1', title: 'Obtenir des informations', prep: 60, speak: 180,
      card: '<p class="pm-nh">APPRENEZ À CONDUIRE EN TOUTE CONFIANCE</p><p>École de conduite Belle Route</p><p>Cours pour débutants et cours de perfectionnement<br>Leçons le jour, le soir et la fin de semaine</p><p><b>Première leçon à moitié prix !</b></p>',
      task: 'Vous avez vu cette annonce et vous êtes intéressé(e). Vous téléphonez à l’école de conduite pour obtenir des informations. Posez une dizaine de questions (prix, horaires, nombre de leçons, moniteurs, voitures, examen…).',
      help: 'Role-play. In the real exam the examiner answers each question. Here, ask your questions one after another, imagine the answers, and keep the conversation natural: greet, explain why you are calling, use « vous », and thank the person at the end. Aim for 8 to 10 different questions.',
      open: "École de conduite Belle Route, bonjour ! Comment puis-je vous aider ?",
      matches: 'Matches TEF Canada Speaking Section A (obtenir des informations) and TCF Canada Speaking Task 2 (exercice en interaction).' },
    t2: { label: 'Task 2', title: 'Donner son opinion et la défendre', prep: 60, speak: 150, reply: 90,
      topic: '« Tous les élèves devraient apprendre à cuisiner à l’école. »',
      task: 'Êtes-vous d’accord ? Donnez votre opinion et défendez-la avec des arguments et des exemples.',
      help: 'Speak for up to 2½ minutes. The examiner will then challenge you, and you have up to 1½ minutes to defend your view.',
      open: "Je vous écoute. Quelle est votre opinion ?",
      push: "Je comprends votre point de vue, mais tout le monde ne le partage pas. Que répondriez-vous à quelqu'un qui pense exactement le contraire ? Donnez-moi un exemple concret.",
      matches: 'Matches TCF Canada Speaking Task 3 (exprimer un point de vue) and TEF Canada Speaking Section B (convaincre).' }
  }
};
