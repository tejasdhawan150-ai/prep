/* PrepEve French practice test 4 (TEF Canada / TCF Canada style). Original content written for PrepEve.
   All people, places, companies and figures are fictional.
   Listening scripts are data: each line is [voice, speaker, text], voice F = female, M = male.
   Recorded audio: set `audio` to a folder (for example '/assets/mock-fr/audio/test4/') holding
   co-intro.mp3 and one file per recording named after its id (co01.mp3 ... co10.mp3, each including
   the "Document N" announcement). Any file that is missing falls back to browser speech. */
window.PE_TEST = {
  id: 'fr4',
  title: 'French Practice Test 4 (TEF & TCF Canada)',
  audio: null,

  co: {
    intro: "Épreuve de compréhension orale. Vous allez entendre dix documents. Chaque document est diffusé une seule fois. Lisez les questions, écoutez le document, puis choisissez la bonne réponse.",
    clips: [
      { id: 'co01', title: 'Document 1', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A voicemail message.',
        script: [['F', 'Secrétaire', "Bonjour, monsieur Rahman. C'est l'école des Pommiers. Rassurez-vous, votre fils Adam va bien et il est arrivé à l'heure. Mais il a oublié son repas de midi à la maison. Pouvez-vous l'apporter au secrétariat avant onze heures trente ? Sinon, nous lui donnerons un sandwich. Merci !"]],
        items: [
          { n: 1, lvl: 'A2', q: 'Quel est le problème d’Adam ?',
            o: ['Il n’a pas son repas.', 'Il est malade.', 'Il est arrivé en retard.', 'Il a perdu son sac.'], a: 'A',
            why: '« Il a oublié son repas de midi à la maison. » The secretary says he is fine (« va bien ») and that he arrived « à l’heure ».' }
        ] },
      { id: 'co02', title: 'Document 2', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'An announcement in a theatre.',
        script: [['F', 'Annonce', "Mesdames et messieurs, le spectacle va commencer. Il dure une heure trente, sans entracte. Les photos sont interdites pendant la représentation, mais les comédiens vous attendront dans le hall, à la fin, pour en prendre avec vous. Bonne soirée !"]],
        items: [
          { n: 2, lvl: 'A2', q: 'Quand le public pourra-t-il prendre des photos ?',
            o: ['Avant le spectacle.', 'Pendant le spectacle.', 'À l’entracte.', 'Après le spectacle.'], a: 'D',
            why: 'The actors will be in the hall « à la fin, pour en prendre avec vous » (en = photos). Photos are « interdites pendant la représentation » and there is no interval.' }
        ] },
      { id: 'co03', title: 'Document 3', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A conversation in a shoe shop.',
        script: [
          ['F', 'Cliente', "Ces bottes sont très jolies et le prix me convient, mais elles me font mal aux pieds."],
          ['M', 'Vendeur', "Vous voulez essayer la pointure au-dessus ? Par contre, je ne l'ai plus en marron, seulement en noir."],
          ['F', 'Cliente', "En noir, c'est parfait."]],
        items: [
          { n: 3, lvl: 'A2', q: 'Pourquoi la cliente ne prend-elle pas ces bottes ?',
            o: ['Elles sont trop chères.', 'Elles sont trop petites.', 'Elles ne sont pas belles.', 'Elles n’existent pas en noir.'], a: 'B',
            why: 'The boots hurt her feet, so the salesman offers « la pointure au-dessus » (the next size up). She finds them « très jolies » and « le prix me convient ».' }
        ] },
      { id: 'co04', title: 'Document 4', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'Sports news on the radio.',
        script: [['M', 'Présentateur', "Et maintenant, le hockey. Belle victoire des Lynx de Val-Doré, hier soir, quatre à deux contre les Faucons ! Pourtant, la soirée avait mal commencé : après la première période, les Faucons menaient deux à zéro. Les Lynx joueront leur prochain match vendredi, à Sherbrooke. Il reste encore quelques billets."]],
        items: [
          { n: 4, lvl: 'A2', q: 'Que s’est-il passé hier soir ?',
            o: ['Les Faucons ont gagné le match.', 'Les deux équipes ont fait match nul.', 'Les Lynx ont gagné le match.', 'Le match a été reporté à vendredi.'], a: 'C',
            why: '« Belle victoire des Lynx… quatre à deux. » The Falcons were ahead only after the first period, and Friday is the Lynx’s next match.' }
        ] },
      { id: 'co05', title: 'Document 5', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A voicemail from a friend.',
        script: [['F', 'Sophie', "Malik, c'est Sophie. Je suis au cinéma et le film commence dans dix minutes ! J'ai déjà nos billets, alors ne passe pas à la caisse. Il fait trop froid pour rester dehors : je t'attends à l'intérieur, à côté de l'escalier. Dépêche-toi !"]],
        items: [
          { n: 5, lvl: 'A2', q: 'Où Malik doit-il retrouver Sophie ?',
            o: ['Devant le cinéma.', 'À la caisse.', 'Près de l’escalier.', 'Dans la salle.'], a: 'C',
            why: '« Je t’attends à l’intérieur, à côté de l’escalier. » It is too cold outside, and he does not need the ticket desk because she already has « nos billets ».' }
        ] },
      { id: 'co06', title: 'Document 6', type: 'Conversations', acc: 'CA', read: 15, answer: 12,
        intro: 'A phone call to the lost property office.',
        script: [
          ['F', 'Employée', "Service des objets trouvés, bonjour."],
          ['M', 'Voyageur', "Bonjour. J'ai oublié mon sac à dos hier soir dans l'autobus quarante-deux."],
          ['F', 'Employée', "Comment est-il ?"],
          ['M', 'Voyageur', "Bleu foncé, avec une poche rouge. Dedans, il y a un ordinateur, des clés et mes notes de cours. Heureusement, j'avais mon portefeuille sur moi !"],
          ['F', 'Employée', "Très bien, je note."],
          ['M', 'Voyageur', "L'ordinateur est vieux, et j'ai un double des clés. Mais sans mes notes, je ne peux pas étudier, et mon examen est lundi."],
          ['F', 'Employée', "Je comprends. Les sacs trouvés hier n'arriveront ici que demain matin."],
          ['M', 'Voyageur', "Est-ce que je dois passer à votre bureau ?"],
          ['F', 'Employée', "Non, ce n'est pas la peine. Laissez-moi votre numéro. Si nous avons votre sac, je vous appellerai avant midi."],
          ['M', 'Voyageur', "Merci beaucoup, madame."]],
        items: [
          { n: 6, lvl: 'B1', q: 'Qu’est-ce que l’homme veut surtout retrouver ?',
            o: ['Ses notes de cours.', 'Son ordinateur.', 'Ses clés.', 'Son portefeuille.'], a: 'A',
            why: '« Sans mes notes, je ne peux pas étudier, et mon examen est lundi. » The computer is old, he has spare keys (« un double »), and his wallet was not in the bag.' },
          { n: 7, lvl: 'B1', q: 'Que va-t-il se passer demain, si le sac est retrouvé ?',
            o: ['L’homme téléphonera au bureau.', 'L’homme recevra son sac chez lui.', 'L’homme ira chercher son sac dans l’autobus.', 'L’homme recevra un appel de l’employée.'], a: 'D',
            why: 'The employee takes his number and says « je vous appellerai avant midi ». He does not have to call or come in before that (« ce n’est pas la peine »).' }
        ] },
      { id: 'co07', title: 'Document 7', type: 'Conversations', acc: 'FR', read: 15, answer: 12,
        intro: 'Two friends plan a weekend away.',
        script: [
          ['F', 'Clara', "Adrien, j'ai fait les comptes pour la maison au bord du lac. À huit, ça fait cent vingt dollars par personne."],
          ['M', 'Adrien', "C'est raisonnable. Mais Lucie et Omar viennent de m'écrire : ils ne seront finalement pas des nôtres."],
          ['F', 'Clara', "Zut ! À six, ça va coûter plus cher. On cherche quelque chose de plus petit ?"],
          ['M', 'Adrien', "Trop tard, l'acompte n'est pas remboursable. On pourrait plutôt inviter deux autres personnes. Mon cousin n'a rien de prévu ce week-end-là."],
          ['F', 'Clara', "Celui qui cuisine si bien ? Excellente idée ! Appelle-le vite. De mon côté, je vais en parler à ma collègue Mei."],
          ['M', 'Adrien', "Ça marche. Et les courses ?"],
          ['F', 'Clara', "On verra ça jeudi, quand on saura combien on est."]],
        items: [
          { n: 8, lvl: 'B1', q: 'Quel est le problème de Clara et Adrien ?',
            o: ['La maison n’est plus disponible.', 'Deux amis ne peuvent plus venir.', 'Ils n’ont pas versé l’acompte.', 'La maison est trop petite pour huit.'], a: 'B',
            why: 'Lucie and Omar « ne seront finalement pas des nôtres » (won’t be joining us), so the price per person goes up. The deposit is already paid and cannot be refunded.' },
          { n: 9, lvl: 'B1', q: 'Quelle solution choisissent-ils ?',
            o: ['Louer une maison moins chère.', 'Demander le remboursement de l’acompte.', 'Partir à six et payer davantage.', 'Trouver deux personnes de plus.'], a: 'D',
            why: 'Adrien suggests « inviter deux autres personnes », his cousin and maybe Mei, and Clara answers « Excellente idée ! ». A smaller house was her idea, but it is « trop tard ».' }
        ] },
      { id: 'co08', title: 'Document 8', type: 'Announcements', acc: 'CA', read: 12, answer: 10,
        intro: 'Local information from the town.',
        script: [['M', 'Annonce', "Information municipale. À partir du premier mai, le camion ramassera les déchets de cuisine chaque semaine, et non plus toutes les deux semaines. Il passera toujours le mercredi. Pour éviter les odeurs, sortez votre bac le matin même, avant sept heures, et non la veille. Les sacs en plastique restent interdits. Si votre bac est trop petit, la ville vous en fournira un autre gratuitement."]],
        items: [
          { n: 10, lvl: 'B1', q: 'Quelle est la nouveauté à partir du premier mai ?',
            o: ['Le jour de la collecte change.', 'Les sacs en plastique sont interdits.', 'Le camion passe plus souvent.', 'Les bacs deviennent payants.'], a: 'C',
            why: 'The lorry will come « chaque semaine, et non plus toutes les deux semaines ». It is still Wednesday, plastic bags « restent interdits » (already banned), and another bin is free.' }
        ] },
      { id: 'co09', title: 'Document 9', type: 'News report', acc: 'CA', read: 20, answer: 15,
        intro: 'A radio news report.',
        script: [['F', 'Journaliste', "À Clairmont-sur-Mer, l'autobus municipal roulait presque vide. Depuis l'automne, il n'a plus ni trajet fixe ni horaire. Les habitants réservent sur une application, au plus tard une heure avant de partir, et un minibus passe les prendre à l'arrêt le plus proche. Le service transporte deux fois plus de monde, sans coûter un sou de plus à la ville. Tout n'a pas été simple. Il faut parfois accepter un détour et, au début, plusieurs personnes âgées restaient chez elles, perdues devant leur écran. La ville a donc ouvert une ligne téléphonique, où répond une vraie personne. C'est là que tout a changé, affirme la responsable, Mireille Cyr : on croyait avoir besoin d'une bonne application, il nous fallait surtout une bonne oreille."]],
        items: [
          { n: 11, lvl: 'B2', q: 'Qu’est-ce qui caractérise le nouveau service d’autobus ?',
            o: ['Ses trajets dépendent des réservations.', 'Il passe plus souvent aux mêmes arrêts.', 'Il va chercher les gens devant leur porte.', 'Il coûte moins cher aux passagers.'], a: 'A',
            why: 'The bus has « ni trajet fixe ni horaire »: people book and a minibus comes. It picks them up « à l’arrêt le plus proche », not at their door, and nothing is said about fares.' },
          { n: 12, lvl: 'B2', q: 'Selon la responsable, qu’est-ce qui a fait le succès du service ?',
            o: ['La qualité de l’application.', 'La possibilité de parler à quelqu’un.', 'La rapidité des déplacements.', 'La gratuité pour les personnes âgées.'], a: 'B',
            why: 'Everything changed with the phone line « où répond une vraie personne »: they needed « surtout une bonne oreille » (a good listener). Trips can even include a detour.' }
        ] },
      { id: 'co10', title: 'Document 10', type: 'Interview', acc: 'FR', read: 25, answer: 18,
        intro: 'A radio interview with a researcher on food waste.',
        script: [
          ['M', 'Journaliste', "Madame Okoye, vous étudiez le gaspillage alimentaire. Qui jette le plus : les magasins, les restaurants ou nous ?"],
          ['F', 'Chercheuse', "On montre volontiers du doigt les supermarchés, parce que leurs poubelles se voient. Mais une grande partie du gaspillage a lieu à la maison, en silence : un yaourt oublié, une salade fanée, un reste de pâtes. Et quand j'interroge les familles, chacune est persuadée que ce sont les voisins qui jettent."],
          ['M', 'Journaliste', "Les dates sur les emballages y sont-elles pour quelque chose ?"],
          ['F', 'Chercheuse', "Tout à fait. La mention meilleur avant, c'est une question de qualité, pas de danger. Passé cette date, un biscuit sera peut-être moins croustillant, c'est tout. Pourtant, beaucoup de gens le jettent sans même ouvrir le paquet."],
          ['M', 'Journaliste', "Que conseillez-vous aux familles ?"],
          ['F', 'Chercheuse', "On recommande toujours de faire une liste avant d'aller au magasin. Très bien, mais encore faut-il savoir ce qu'on a déjà ! Moi, je propose une soirée par semaine sans courses et sans recette : on ouvre le réfrigérateur et on se débrouille avec ce qui reste. On découvre vite tout ce qu'on achète pour rien."]],
        items: [
          { n: 13, lvl: 'B2', q: 'Qu’est-ce que la chercheuse remarque chez les familles qu’elle interroge ?',
            o: ['Elles ont honte de parler de leurs poubelles.', 'Elles accusent surtout les restaurants.', 'Elles savent très bien ce qu’elles jettent.', 'Elles pensent que les autres gaspillent plus qu’elles.'], a: 'D',
            why: 'Each family « est persuadée que ce sont les voisins qui jettent ». In fact, much of the waste happens at home, « en silence », without people noticing.' },
          { n: 14, lvl: 'B2', q: 'Que dit-elle de la mention « meilleur avant » ?',
            o: ['Elle est souvent mal comprise.', 'Elle devrait être plus visible.', 'Elle signale un risque pour la santé.', 'Elle est inutile sur les biscuits.'], a: 'A',
            why: 'The date is about « qualité, pas de danger », but many people throw the food away without opening the packet. They read it as a safety warning, which it is not.' },
          { n: 15, lvl: 'B2', q: 'Quelle habitude recommande-t-elle en priorité ?',
            o: ['Écrire une liste avant de faire les courses.', 'Cuisiner régulièrement avec ce qu’on a chez soi.', 'Essayer une nouvelle recette chaque semaine.', 'Aller au magasin une seule fois par semaine.'], a: 'B',
            why: 'She suggests one evening a week « sans courses et sans recette »: « on se débrouille avec ce qui reste ». The list is everyone else’s advice, and she thinks it is not enough.' }
        ] }
    ]
  },

  ce: {
    time: 1500,
    docs: [
      { title: 'Document 1', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">CHAT PERDU</p><p>Milo, chat roux aux yeux verts, a disparu dimanche près du parc. Il porte un collier bleu.</p><p>Il a peur des inconnus : n’essayez pas de l’attraper. Si vous le voyez, appelez-moi tout de suite, même la nuit.</p><p>Lina, 555-0178</p></div>',
        items: [
          { n: 1, lvl: 'A2', q: 'Que faut-il faire si on voit Milo ?',
            o: ['Le ramener au parc.', 'L’attraper doucement.', 'Téléphoner à Lina.', 'Lui enlever son collier.'], a: 'C',
            why: '« Si vous le voyez, appelez-moi tout de suite. » The cat is afraid of strangers, so people must not try to catch him (« n’essayez pas de l’attraper »).' }
        ] },
      { title: 'Document 2', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">COURS DE GUITARE</p><p>Débutants de tout âge. Leçons chez vous, le soir.</p><p>Pas encore d’instrument ? Je vous laisse une de mes guitares pendant le premier mois, sans frais.</p><p>Samuel, 555-0123</p></div>',
        items: [
          { n: 2, lvl: 'A2', q: 'Qu’est-ce que Samuel propose aux élèves qui n’ont pas de guitare ?',
            o: ['De leur en vendre une.', 'De leur en prêter une.', 'De venir jouer chez lui.', 'De commencer le mois suivant.'], a: 'B',
            why: '« Je vous laisse une de mes guitares pendant le premier mois, sans frais »: he lends it, free of charge. The lessons are at the student’s home (« chez vous »).' }
        ] },
      { title: 'Document 3', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">LE TOURNESOL – MENU DU MIDI</p><p>Du lundi au vendredi, de 11 h 30 à 14 h</p><p>Soupe et plat : 16 $<br>Plat et dessert : 18 $<br>Soupe, plat et dessert : 21 $</p><p>Café offert avec chaque menu.<br>Jus de fruits : 3 $</p><p>Plat du jour à emporter : 13 $</p></div>',
        items: [
          { n: 3, lvl: 'A2', q: 'Qu’est-ce qui est compris dans tous les menus ?',
            o: ['Une soupe.', 'Un dessert.', 'Un jus de fruits.', 'Un café.'], a: 'D',
            why: '« Café offert avec chaque menu. » The soup and the dessert are each in only two of the three menus, and the juice costs 3 $.' }
        ] },
      { title: 'Document 4', type: 'Notices and short texts',
        html: '<div class="pm-notice pm-sms"><p class="pm-nh">Message texte</p><p>Salut Naïma ! J’ai enfin réussi mon examen de conduite, et c’est grâce à tes conseils. Je t’invite au restaurant vendredi soir. Je passe te chercher à 19 h… en voiture, bien sûr !<br>Pablo</p></div>',
        items: [
          { n: 4, lvl: 'A2', q: 'Pourquoi Pablo invite-t-il Naïma au restaurant ?',
            o: ['Pour la remercier de son aide.', 'Pour lui demander des conseils.', 'Pour fêter son anniversaire.', 'Pour lui apprendre à conduire.'], a: 'A',
            why: 'He passed his driving test « grâce à tes conseils » (thanks to her advice), so he takes her out to dinner. She has already given the advice.' }
        ] },
      { title: 'Document 5', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">SALLE DE LAVAGE – RÈGLEMENT</p><ul><li>Ouverte tous les jours, de 7 h à 22 h.</li><li>Les machines fonctionnent avec une carte, en vente chez le concierge.</li><li>Un lavage dure une heure.</li></ul></div>',
        items: [
          { n: 5, lvl: 'A2', q: 'Un locataire a sa carte et veut faire une lessive à 21 h 30. Quel est le problème ?',
            o: ['Le concierge est déjà parti.', 'Les machines ne marchent pas le soir.', 'Sa carte n’est plus valable.', 'La salle fermera trop tôt.'], a: 'D',
            why: 'The room is open « de 7 h à 22 h » and « un lavage dure une heure », so the wash would not be finished before closing time. He already has a card.' }
        ] },
      { title: 'Document 6', type: 'Emails',
        html: '<div class="pm-mail"><p class="pm-mh"><b>De :</b> Josée Bergeron, Meubles Horizon<br><b>À :</b> David Kowalski<br><b>Objet :</b> Votre commande du 4 avril</p><p>Bonjour Monsieur Kowalski,</p><p>La table que vous avez commandée devait vous être livrée ce vendredi. Malheureusement, au moment de l’emballer, nous avons remarqué qu’un des pieds était abîmé. Notre atelier vous en fabrique une nouvelle, ce qui prendra environ trois semaines.</p><p>Vos six chaises, elles, sont prêtes. Souhaitez-vous les recevoir vendredi, comme prévu, ou préférez-vous attendre et tout recevoir en même temps ? Merci de nous répondre d’ici mercredi.</p><p>Pour nous faire pardonner, nous vous rendons les 60 $ que vous avez payés pour le transport. Cette somme sera versée sur votre carte de crédit ; vous n’avez rien à faire.</p><p>Bien sûr, si vous préférez annuler votre commande, nous vous rembourserons la totalité du montant.</p><p>Avec toutes nos excuses,</p><p>Josée Bergeron<br>Service à la clientèle</p></div>',
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi la table n’arrivera-t-elle pas vendredi ?',
            o: ['Elle avait un défaut.', 'Elle n’a pas été payée.', 'Elle n’est plus fabriquée.', 'Elle a été vendue à un autre client.'], a: 'A',
            why: '« Un des pieds était abîmé » (one of the legs was damaged), so the workshop is making a new one. The table is therefore still produced.' },
          { n: 7, lvl: 'B1', q: 'Qu’est-ce que M. Kowalski doit décider avant mercredi ?',
            o: ['Quel modèle de table il préfère.', 'Quand il veut recevoir les chaises.', 'Comment il veut être remboursé.', 'À quelle heure il veut être livré.'], a: 'B',
            why: 'The chairs are ready: he can have them on Friday « comme prévu » or « tout recevoir en même temps ». The refund goes to his card and he has « rien à faire ».' },
          { n: 8, lvl: 'B1', q: 'Qu’est-ce que l’entreprise lui offre pour s’excuser ?',
            o: ['Un rabais sur les chaises.', 'Une table plus solide.', 'La livraison gratuite.', 'Un bon d’achat de 60 $.'], a: 'C',
            why: '« Nous vous rendons les 60 $ que vous avez payés pour le transport »: he gets back the delivery cost. It is money on his card, not a voucher.' }
        ] },
      { title: 'Document 7', type: 'Practical information',
        html: '<div class="pm-mail"><p class="pm-nh">Un arbre gratuit pour votre terrain</p><p>Pour rendre les rues plus fraîches en été, la ville de Belle-Anse offre chaque printemps 400 jeunes arbres à ses habitants. Vous avez le choix entre un érable, un bouleau et un pommier.</p><p>Remplissez le formulaire en ligne avant le 31 mars et joignez-y une photo de l’endroit prévu : un employé s’assurera que l’arbre aura assez d’espace. Si vous êtes locataire, ajoutez l’accord écrit du propriétaire.</p><p>La distribution aura lieu le samedi 3 mai, derrière l’hôtel de ville. La ville ne livre pas les arbres et ne les plante pas, mais des jardiniers montreront sur place comment faire.</p></div>',
        items: [
          { n: 9, lvl: 'B1', q: 'À quoi sert la photo demandée ?',
            o: ['À vérifier que l’endroit convient.', 'À choisir l’espèce de l’arbre.', 'À prouver qu’on est propriétaire.', 'À participer à un concours.'], a: 'A',
            why: 'The photo shows « l’endroit prévu » so that an employee can check « que l’arbre aura assez d’espace ». Tenants prove they have permission with a written agreement, not with the photo.' },
          { n: 10, lvl: 'B1', q: 'Que devront faire les personnes qui recevront un arbre ?',
            o: ['Payer la livraison.', 'Le planter elles-mêmes.', 'Attendre la visite d’un jardinier.', 'Aider à la distribution.'], a: 'B',
            why: 'The town « ne livre pas les arbres et ne les plante pas ». Gardeners will only show how to do it, on 3 May, behind the town hall.' }
        ] },
      { title: 'Document 8', type: 'Article',
        html: '<h4 class="pm-at">Louer ses vêtements : une bonne affaire pour la planète ?</h4><p>Une robe portée une seule fois, un manteau oublié au fond d’un placard : nos armoires débordent. La jeune entreprise Penderie a trouvé une réponse, l’abonnement. Chaque mois, ses clientes reçoivent quatre vêtements, les portent, puis les renvoient.</p><p>Sur le papier, l’idée est séduisante : une même veste peut servir à vingt personnes. Mais quand on les interroge, les abonnées parlent surtout du plaisir de changer de style sans se ruiner. L’environnement arrive loin derrière.</p><p>C’est pourtant sur ce point que le modèle se défend le moins bien. Entre deux locations, il faut transporter le vêtement, le nettoyer et l’emballer de nouveau. Faire venir une robe par camion pour une seule soirée peut polluer davantage que d’en acheter une et de la porter pendant dix ans.</p><p>Pour Anaïs Ferrand, qui enseigne la mode durable, la question est mal posée. « Nous cherchons sans cesse une nouvelle manière de consommer, remarque-t-elle. Or, le vêtement le plus écologique n’est ni loué ni acheté : il est déjà dans votre placard. »</p>',
        items: [
          { n: 11, lvl: 'B2', q: 'Qu’est-ce qui attire surtout les abonnées de Penderie ?',
            o: ['La protection de l’environnement.', 'La qualité des vêtements proposés.', 'La rapidité de la livraison.', 'La variété à un prix raisonnable.'], a: 'D',
            why: 'They mainly talk about « changer de style sans se ruiner » (without spending a fortune). The environment comes « loin derrière » (far behind).' },
          { n: 12, lvl: 'B2', q: 'Selon l’article, dans quel cas la location est-elle peu écologique ?',
            o: ['Quand un vêtement est porté par vingt personnes.', 'Quand on garde un vêtement tout un mois.', 'Quand un vêtement voyage pour être porté une seule fois.', 'Quand les clientes choisissent des vêtements chers.'], a: 'C',
            why: 'Bringing a dress by lorry « pour une seule soirée » can pollute more than buying one and wearing it for years. Sharing one jacket between twenty people is the good side of the idea.' },
          { n: 13, lvl: 'B2', q: 'Que pense Anaïs Ferrand ?',
            o: ['La location est préférable à l’achat.', 'Il faudrait d’abord porter ce que l’on a déjà.', 'La mode durable reste trop chère pour beaucoup de gens.', 'Il faut inventer d’autres façons de consommer.'], a: 'B',
            why: 'The greenest garment « n’est ni loué ni acheté : il est déjà dans votre placard ». She criticises the search for « une nouvelle manière de consommer », so D is the opposite of her view.' }
        ] },
      { title: 'Document 9', type: 'Opinion text',
        html: '<h4 class="pm-at">Lettre d’opinion – Éloge du stylo</h4><p>En février, au bureau, une panne nous a privés d’ordinateurs pendant deux jours. J’ai dû prendre des notes à la main, ce que je n’avais pas fait depuis l’université. Mes collègues souriaient ; j’avais moi-même l’impression de sortir un objet de musée.</p><p>Une surprise m’attendait le lendemain : je me souvenais de tout. Au clavier, je recopie chaque phrase sans vraiment l’écouter. Au stylo, je suis trop lente pour tout noter. Je suis donc obligée de choisir, c’est-à-dire de comprendre. Depuis, un cahier m’accompagne à chaque réunion.</p><p>On me dira que mon écriture est illisible et qu’on ne retrouve rien dans un cahier. Je plaide coupable, et je garde d’ailleurs mon ordinateur pour les longs rapports. Mais quand une école annonce fièrement que ses élèves n’écriront plus que sur des écrans, je me demande si elle ne leur retire pas un outil pour penser.</p><p><i>Florence Gauthier, Moncton</i></p>',
        items: [
          { n: 14, lvl: 'B2', q: 'Pourquoi l’auteure retient-elle mieux ce qu’elle écrit à la main ?',
            o: ['Parce qu’elle relit plus souvent ses notes.', 'Parce qu’elle a le temps de tout noter.', 'Parce qu’elle est moins distraite par ses collègues.', 'Parce qu’elle doit sélectionner l’essentiel.'], a: 'D',
            why: 'With a pen she is « trop lente pour tout noter », so she is « obligée de choisir, c’est-à-dire de comprendre ». It is the lack of time that helps her, so B is wrong.' },
          { n: 15, lvl: 'B2', q: 'Quelle est la position de l’auteure ?',
            o: ['Les ordinateurs n’ont pas leur place à l’école.', 'Les élèves devraient soigner davantage leur écriture.', 'Le stylo reste utile à côté de l’ordinateur.', 'L’écriture à la main convient mal au travail.'], a: 'C',
            why: 'She keeps her computer « pour les longs rapports » but takes notes by hand. She criticises schools where pupils write only on screens because they lose « un outil pour penser ».' }
        ] }
    ]
  },

  ee: {
    time: 2700,
    t1: { label: 'Task 1', min: 60, max: 120, mins: 15,
      prompt: '<p>Une amie qui habite dans une autre province passera trois jours dans votre ville au mois de juillet. Elle vous a écrit pour vous demander des conseils.</p><p>Répondez-lui pour :</p><ul><li>dire ce que vous pensez de son projet de voyage ;</li><li>lui recommander deux activités et expliquer votre choix ;</li><li>lui proposer un moment et un endroit pour vous voir.</li></ul><p><b>60 à 120 mots.</b></p>',
      matches: 'Closest to TCF Canada Writing Task 1 (a practical message of 60 to 120 words). TEF Canada’s first writing task is different: there you continue a short news story.' },
    t2: { label: 'Task 2', min: 120, max: 180, mins: 30,
      prompt: '<p>Chaque été, votre ville offre un grand feu d’artifice à ses habitants. Cette année, elle propose de le remplacer par un spectacle de lumières, sans bruit et sans fumée. Le journal régional publie les réactions des lecteurs.</p><p>Écrivez un texte pour donner votre opinion sur ce changement. Présentez au moins deux arguments précis et illustrez-les par des exemples.</p><p><b>120 à 180 mots.</b></p>',
      matches: 'Like TCF Canada Writing Task 3 and TEF Canada Writing Section B, you take a position and argue for it. TEF Canada Section B asks for a longer text than this.' }
  },

  eo: {
    t1: { label: 'Task 1', title: 'Obtenir des informations', prep: 60, speak: 180,
      card: '<p class="pm-nh">SALLE À LOUER POUR VOS FÊTES</p><p>La Grange des Trois Ormes</p><p>Anniversaires, mariages, réunions de famille…<br>Cuisine équipée, terrasse et grand jardin</p><p><b>Visites sur rendez-vous</b></p>',
      task: 'Vous avez vu cette annonce et vous êtes intéressé(e). Vous téléphonez au responsable de la salle pour obtenir des informations. Posez une dizaine de questions (prix, dates, nombre d’invités, horaires, cuisine, musique, stationnement…).',
      help: 'Role-play. In the real exam the examiner answers each question. Here, ask your questions one after another, imagine the answers, and keep the conversation natural: greet, explain why you are calling, use « vous », and thank the person at the end. Aim for 8 to 10 different questions.',
      open: "La Grange des Trois Ormes, bonjour ! Je vous écoute.",
      matches: 'Matches TEF Canada Speaking Section A (obtenir des informations) and TCF Canada Speaking Task 2 (exercice en interaction).' },
    t2: { label: 'Task 2', title: 'Donner son opinion et la défendre', prep: 60, speak: 150, reply: 90,
      topic: '« Il faut acheter dans les petits commerces de son quartier, même si c’est plus cher. »',
      task: 'Êtes-vous d’accord ? Donnez votre opinion et défendez-la avec des arguments et des exemples.',
      help: 'Speak for up to 2½ minutes. The examiner will then challenge you, and you have up to 1½ minutes to defend your view.',
      open: "Je vous écoute. Êtes-vous d'accord avec cette idée ?",
      push: "Imaginez maintenant que je pense exactement le contraire. Comment feriez-vous pour me convaincre ? Donnez-moi un exemple tiré de votre expérience.",
      matches: 'Matches TCF Canada Speaking Task 3 (exprimer un point de vue) and TEF Canada Speaking Section B (convaincre).' }
  }
};
