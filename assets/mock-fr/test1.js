/* PrepEve French practice test 1 (TEF Canada / TCF Canada style). Original content written for PrepEve.
   All people, places, companies and figures are fictional.
   Listening scripts are data: each line is [voice, speaker, text], voice F = female, M = male.
   Recorded audio: set `audio` to a folder (for example '/assets/mock-fr/audio/t1/') holding
   co-intro.mp3 and one file per recording named after its id (co01.mp3 ... co10.mp3, each including
   the "Document N" announcement). Any file that is missing falls back to browser speech. */
window.PE_TEST = {
  id: 'fr1',
  title: 'French Practice Test 1 (TEF & TCF Canada)',
  audio: '/assets/mock-fr/audio/t1/',

  co: {
    intro: "Épreuve de compréhension orale. Vous allez entendre dix documents. Chaque document est diffusé une seule fois. Lisez les questions, écoutez le document, puis choisissez la bonne réponse.",
    clips: [
      { id: 'co01', title: 'Document 1', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A voicemail message.',
        script: [['F', 'Réceptionniste', "Bonjour, ici la clinique dentaire du boulevard Saint-Laurent. Ce message est pour madame Sharma. Votre rendez-vous de jeudi à dix heures est annulé, car la dentiste est malade. Nous pouvons vous proposer lundi prochain à quatorze heures. Merci de nous rappeler pour confirmer. Bonne journée !"]],
        items: [
          { n: 1, lvl: 'A2', q: 'Pourquoi la clinique appelle-t-elle madame Sharma ?',
            o: ['Pour confirmer que son rendez-vous de jeudi est bien maintenu.', 'Pour lui demander de payer la facture de sa dernière visite.', 'Pour annuler son rendez-vous et lui proposer une autre date.', 'Pour lui donner les résultats d\u2019un examen.'], a: 'C',
            why: 'The receptionist says the Thursday appointment \u00ab est annulé \u00bb because the dentist is ill, and offers \u00ab lundi prochain à quatorze heures \u00bb instead.' }
        ] },
      { id: 'co02', title: 'Document 2', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'An announcement in a shop.',
        script: [['F', 'Annonce', "Chers clients, votre attention, s'il vous plaît. Ce soir, en raison de l'inventaire annuel, notre magasin fermera exceptionnellement à dix-huit heures. Demain matin, nous ouvrirons à l'heure habituelle, à huit heures. Merci de votre compréhension."]],
        items: [
          { n: 2, lvl: 'A2', q: 'Qu\u2019annonce-t-on aux clients ?',
            o: ['Le magasin fermera plus tôt ce soir.', 'Le magasin sera fermé demain.', 'Le magasin ouvrira plus tard demain matin.', 'Le magasin fermera pour des travaux.'], a: 'A',
            why: '\u00ab Ce soir\u2026 notre magasin fermera exceptionnellement à dix-huit heures \u00bb because of the yearly stocktaking (\u00ab l\u2019inventaire \u00bb). Tomorrow it opens \u00ab à l\u2019heure habituelle \u00bb, so B and C are wrong.' }
        ] },
      { id: 'co03', title: 'Document 3', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'Two colleagues talk.',
        script: [
          ['M', 'Collègue', "Tu viens manger avec nous ce midi ? On va au petit restaurant vietnamien en face du bureau."],
          ['F', 'Collègue', "J'aimerais bien, mais j'ai une réunion à midi et quart. Je vais manger un sandwich à mon bureau. Demain, peut-être ?"]],
        items: [
          { n: 3, lvl: 'A2', q: 'Que va faire la femme ce midi ?',
            o: ['Aller au restaurant vietnamien.', 'Rentrer manger chez elle.', 'Préparer la réunion avec son collègue.', 'Manger à son bureau.'], a: 'D',
            why: 'She has a meeting at 12:15, so she says \u00ab je vais manger un sandwich à mon bureau \u00bb. She would like to go to the restaurant, but \u00ab demain, peut-être \u00bb.' }
        ] },
      { id: 'co04', title: 'Document 4', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A weather forecast on the radio.',
        script: [['M', 'Présentateur', "Voici la météo pour la région d'Ottawa. Ce matin, le ciel sera ensoleillé, mais il fera très froid : moins douze degrés. Cet après-midi, la neige arrivera par l'ouest. On attend entre quinze et vingt centimètres d'ici demain matin. Soyez prudents sur les routes ce soir !"]],
        items: [
          { n: 4, lvl: 'A2', q: 'Quel temps fera-t-il cet après-midi ?',
            o: ['Il fera beau et froid.', 'Il neigera.', 'Il pleuvra.', 'Il y aura beaucoup de vent.'], a: 'B',
            why: '\u00ab Cet après-midi, la neige arrivera par l\u2019ouest. \u00bb The sunny, very cold weather (A) is for this morning only.' }
        ] },
      { id: 'co05', title: 'Document 5', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A voicemail from a friend.',
        script: [['M', 'Marc', "Salut Priya, c'est Marc. Pour samedi, finalement, on ne fait pas le pique-nique au parc, parce qu'il va pleuvoir. On se retrouve chez moi, à la même heure, à midi. Si tu veux, apporte juste un dessert. À samedi !"]],
        items: [
          { n: 5, lvl: 'A2', q: 'Qu\u2019est-ce qui change pour samedi ?',
            o: ['L\u2019heure du rendez-vous.', 'Le nombre d\u2019invités.', 'Le jour du rendez-vous.', 'Le lieu du rendez-vous.'], a: 'D',
            why: 'The picnic in the park is off because of rain; they now meet \u00ab chez moi \u00bb (at Marc\u2019s place), \u00ab à la même heure \u00bb and still on Saturday.' }
        ] },
      { id: 'co06', title: 'Document 6', type: 'Conversations', acc: 'CA', read: 15, answer: 12,
        intro: 'A phone call about a flat for rent.',
        script: [
          ['F', 'Propriétaire', "Allô ?"],
          ['M', 'Locataire', "Bonjour, madame. Je vous appelle au sujet de l'appartement à louer, rue Laurier. Est-ce qu'il est toujours disponible ?"],
          ['F', 'Propriétaire', "Oui, il est libre à partir du premier juillet. C'est un appartement de deux chambres, au troisième étage, sans ascenseur."],
          ['M', 'Locataire', "D'accord. Et le loyer, c'est combien par mois ?"],
          ['F', 'Propriétaire', "Mille quatre cent cinquante dollars, chauffage inclus. L'électricité est à votre charge."],
          ['M', 'Locataire', "Est-ce que les animaux sont acceptés ? J'ai un petit chat."],
          ['F', 'Propriétaire', "Un chat, pas de problème. Par contre, je n'accepte pas les chiens, à cause des voisins."],
          ['M', 'Locataire', "Parfait. Est-ce que je pourrais le visiter cette semaine ?"],
          ['F', 'Propriétaire', "Mercredi, vers dix-huit heures trente, ça vous irait ?"],
          ['M', 'Locataire', "Très bien. À mercredi, alors."]],
        items: [
          { n: 6, lvl: 'B1', q: 'Qu\u2019est-ce qui est inclus dans le loyer ?',
            o: ['Le chauffage.', 'L\u2019électricité.', 'Le stationnement.', 'Internet.'], a: 'A',
            why: 'The owner says \u00ab chauffage inclus \u00bb and \u00ab l\u2019électricité est à votre charge \u00bb (the tenant pays for electricity). Parking and internet are not mentioned.' },
          { n: 7, lvl: 'B1', q: 'Que dit la propriétaire au sujet des animaux ?',
            o: ['Elle refuse tous les animaux.', 'Elle accepte les petits chiens.', 'Elle accepte les chats, mais pas les chiens.', 'Elle demande un supplément pour les animaux.'], a: 'C',
            why: '\u00ab Un chat, pas de problème. Par contre, je n\u2019accepte pas les chiens. \u00bb \u00ab Par contre \u00bb (on the other hand) introduces the restriction.' }
        ] },
      { id: 'co07', title: 'Document 7', type: 'Conversations', acc: 'FR', read: 15, answer: 12,
        intro: 'Two colleagues talk at work.',
        script: [
          ['F', 'Collègue', "Karim, tu as une minute ? J'ai un problème pour vendredi. Mon fils a un rendez-vous chez le médecin à dix heures, et je suis censée présenter le rapport mensuel au client à la même heure."],
          ['M', 'Karim', "Tu veux que je le présente à ta place ?"],
          ['F', 'Collègue', "Ce serait génial. J'ai déjà préparé les diapositives ; il faudrait juste que tu les relises avant jeudi soir. Je te les envoie par courriel tout à l'heure."],
          ['M', 'Karim', "Pas de souci. Mais en échange, tu pourrais me remplacer à la réunion d'équipe de lundi ? Je serai en formation toute la journée."],
          ['F', 'Collègue', "Marché conclu !"]],
        items: [
          { n: 8, lvl: 'B1', q: 'Que demande la femme à Karim ?',
            o: ['D\u2019accompagner son fils chez le médecin.', 'De présenter le rapport à sa place.', 'De préparer les diapositives.', 'De déplacer le rendez-vous avec le client.'], a: 'B',
            why: 'Karim offers \u00ab Tu veux que je le présente à ta place ? \u00bb and she accepts. The slides are already made; he only has to read them through.' },
          { n: 9, lvl: 'B1', q: 'Que va faire la femme en échange ?',
            o: ['Remplacer Karim à une réunion lundi.', 'Suivre une formation avec lui.', 'Relire son rapport jeudi soir.', 'Lui envoyer le compte rendu de la réunion.'], a: 'A',
            why: 'Karim asks \u00ab tu pourrais me remplacer à la réunion d\u2019équipe de lundi ? \u00bb and she answers \u00ab Marché conclu ! \u00bb (it\u2019s a deal). He is the one going to training.' }
        ] },
      { id: 'co08', title: 'Document 8', type: 'Announcements', acc: 'CA', read: 12, answer: 10,
        intro: 'An announcement for public transport users.',
        script: [['F', 'Annonce', "Avis aux usagers. En raison de travaux d'entretien, le métro ne circulera pas entre les stations Centrale et Parc-des-Érables samedi et dimanche, de six heures à vingt-deux heures. Des autobus gratuits remplaceront le métro sur ce trajet. Prévoyez une vingtaine de minutes supplémentaires pour vos déplacements. Les autres stations de la ligne resteront ouvertes normalement."]],
        items: [
          { n: 10, lvl: 'B1', q: 'Que propose-t-on aux voyageurs pendant les travaux ?',
            o: ['Le remboursement de leur titre de transport.', 'L\u2019utilisation d\u2019une autre ligne de métro.', 'Un service de métro toute la nuit.', 'Des autobus gratuits sur le trajet fermé.'], a: 'D',
            why: '\u00ab Des autobus gratuits remplaceront le métro sur ce trajet. \u00bb Refunds, night service and another line are not mentioned.' }
        ] },
      { id: 'co09', title: 'Document 9', type: 'News report', acc: 'CA', read: 20, answer: 15,
        intro: 'A radio news report.',
        script: [['F', 'Journaliste', "Dans plusieurs petites villes du Québec et du Nouveau-Brunswick, les entreprises peinent à recruter. Pour attirer de nouveaux habitants, certaines municipalités ne se contentent plus de publier des offres d'emploi : elles organisent aussi l'accueil. À Sainte-Aurore-du-Lac, une ville de huit mille habitants, un comité de bénévoles accompagne chaque nouvelle famille pendant sa première année : recherche d'un logement, inscription des enfants à l'école, et même cours de conduite sur la neige. Selon la mairesse, ce suivi personnalisé a changé la donne. Il y a cinq ans, près d'un nouvel arrivant sur deux repartait au bout de quelques mois. Aujourd'hui, huit sur dix décident de rester."]],
        items: [
          { n: 11, lvl: 'B2', q: 'Selon le reportage, qu\u2019est-ce qui distingue l\u2019approche de Sainte-Aurore-du-Lac ?',
            o: ['Elle offre des salaires plus élevés que les grandes villes.', 'Elle construit des logements pour les travailleurs.', 'Elle accompagne les nouveaux arrivants pendant leur première année.', 'Elle recrute uniquement des travailleurs francophones.'], a: 'C',
            why: 'Towns now do more than publish job offers: \u00ab un comité de bénévoles accompagne chaque nouvelle famille pendant sa première année \u00bb. Salaries, new housing and French-only hiring are not mentioned.' },
          { n: 12, lvl: 'B2', q: 'Quel résultat la mairesse attribue-t-elle à ce suivi ?',
            o: ['La population a doublé en cinq ans.', 'La plupart des nouveaux arrivants restent maintenant dans la ville.', 'Les entreprises n\u2019ont plus besoin de recruter.', 'Un nouvel arrivant sur deux repart encore après quelques mois.'], a: 'B',
            why: 'Five years ago almost one newcomer in two left (\u00ab repartait \u00bb, past tense); today \u00ab huit sur dix décident de rester \u00bb. Option D describes the old situation, not today\u2019s.' }
        ] },
      { id: 'co10', title: 'Document 10', type: 'Interview', acc: 'FR', read: 25, answer: 18,
        intro: 'A radio interview with a language researcher.',
        script: [
          ['M', 'Journaliste', "Docteure Lefebvre, on entend souvent dire qu'après trente ans, il est trop tard pour apprendre une langue. Est-ce vrai ?"],
          ['F', 'Linguiste', "C'est une idée reçue tenace, mais elle ne résiste pas aux faits. Il est vrai que les enfants acquièrent plus facilement un accent natif. En revanche, les adultes progressent souvent plus vite au début, parce qu'ils savent organiser leur apprentissage et qu'ils comprennent mieux le fonctionnement de la grammaire."],
          ['M', 'Journaliste', "Alors, qu'est-ce qui fait la différence chez ceux qui réussissent ?"],
          ['F', 'Linguiste', "Moins le talent que la régularité. Vingt minutes par jour valent mieux que trois heures le samedi. Le cerveau a besoin de revoir les mots à intervalles réguliers pour les fixer dans la mémoire à long terme."],
          ['M', 'Journaliste', "Et la peur de faire des erreurs ?"],
          ['F', 'Linguiste', "C'est le principal frein chez les adultes. Beaucoup attendent de parler parfaitement avant d'oser parler. Or, c'est justement en parlant, et en se trompant, qu'on progresse. Je conseille toujours de chercher de vraies occasions de conversation, même courtes, dès les premières semaines."]],
        items: [
          { n: 13, lvl: 'B2', q: 'Selon la linguiste, quel avantage les adultes ont-ils sur les enfants ?',
            o: ['Ils progressent souvent plus vite au début.', 'Ils acquièrent plus facilement un accent natif.', 'Ils retiennent mieux le vocabulaire à long terme.', 'Ils ont moins peur de faire des erreurs.'], a: 'A',
            why: '\u00ab Les adultes progressent souvent plus vite au début \u00bb, because they organise their learning and understand grammar better. A native accent (B) is the children\u2019s advantage; \u00ab en revanche \u00bb (on the other hand) then introduces the adults\u2019 one.' },
          { n: 14, lvl: 'B2', q: 'D\u2019après elle, qu\u2019est-ce qui compte le plus pour réussir ?',
            o: ['Le talent pour les langues.', 'De longues séances d\u2019étude le week-end.', 'Une pratique régulière, un peu chaque jour.', 'Commencer avant l\u2019âge de trente ans.'], a: 'C',
            why: '\u00ab Moins le talent que la régularité \u00bb means regularity matters more than talent: \u00ab vingt minutes par jour valent mieux que trois heures le samedi \u00bb.' },
          { n: 15, lvl: 'B2', q: 'Quel conseil donne-t-elle aux adultes qui ont peur de se tromper ?',
            o: ['Attendre d\u2019avoir un bon niveau avant de parler.', 'Éviter les conversations trop courtes.', 'Étudier d\u2019abord la grammaire en profondeur.', 'Parler dès le début, même en faisant des erreurs.'], a: 'D',
            why: '\u00ab C\u2019est justement en parlant, et en se trompant, qu\u2019on progresse \u00bb, so she advises real conversations \u00ab même courtes, dès les premières semaines \u00bb. Option A is the mistake she describes.' }
        ] }
    ]
  },

  ce: {
    time: 1500,
    docs: [
      { title: 'Document 1', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">AVIS AUX LOCATAIRES</p><p>Le mardi 14 mars, l\u2019eau sera coupée dans tout l\u2019immeuble de 9 h à 13 h en raison de travaux de plomberie.</p><p>Nous vous conseillons de prévoir des réserves d\u2019eau.</p><p>Merci de votre compréhension.<br>Le gestionnaire de l\u2019immeuble</p></div>',
        items: [
          { n: 1, lvl: 'A2', q: 'Que se passera-t-il le 14 mars ?',
            o: ['L\u2019immeuble sera fermé toute la journée.', 'Il n\u2019y aura pas d\u2019eau pendant quelques heures.', 'Les locataires devront payer les travaux.', 'Les locataires devront quitter leur appartement.'], a: 'B',
            why: '\u00ab L\u2019eau sera coupée\u2026 de 9 h à 13 h \u00bb: four hours without water, not a whole day, and nothing about paying or leaving.' }
        ] },
      { title: 'Document 2', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">À VENDRE</p><p>Vélo pour enfant (6 à 9 ans), très bon état, casque inclus. 80 $.</p><p>À récupérer à Laval. Écrivez-moi à s.tremblay@example.com \u2013 pas d\u2019appels, s\u2019il vous plaît.</p><p>Sophie</p></div>',
        items: [
          { n: 2, lvl: 'A2', q: 'Comment faut-il contacter Sophie ?',
            o: ['Par téléphone.', 'En passant chez elle à Laval.', 'Par courriel.', 'Par texto.'], a: 'C',
            why: 'She gives an email address (\u00ab écrivez-moi à\u2026 \u00bb) and asks for \u00ab pas d\u2019appels \u00bb. Laval is only where you collect the bike.' }
        ] },
      { title: 'Document 3', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">BIBLIOTHÈQUE MUNICIPALE</p><p><b>Horaire d\u2019été</b> (du 24 juin au 1<sup>er</sup> septembre)</p><p>Lundi : fermé<br>Du mardi au vendredi : de 10 h à 20 h<br>Samedi et dimanche : de 10 h à 17 h</p><p>Vous pouvez rapporter vos livres 24 heures sur 24 dans la boîte de retour située à l\u2019entrée.</p></div>',
        items: [
          { n: 3, lvl: 'A2', q: 'Quand peut-on rapporter un livre ?',
            o: ['Seulement du mardi au vendredi.', 'Seulement pendant les heures d\u2019ouverture.', 'Uniquement le lundi.', 'À n\u2019importe quel moment.'], a: 'D',
            why: 'Books go in the return box \u00ab 24 heures sur 24 \u00bb, so you can return them at any time, even when the library is closed.' }
        ] },
      { title: 'Document 4', type: 'Notices and short texts',
        html: '<div class="pm-notice pm-sms"><p class="pm-nh">Message texte</p><p>Bonjour à tous ! Je suis prise dans un embouteillage sur l\u2019autoroute 40. J\u2019aurai au moins trente minutes de retard. Commencez l\u2019atelier sans moi, je vous rejoins dès que possible.<br>Julie</p></div>',
        items: [
          { n: 4, lvl: 'A2', q: 'Pourquoi Julie envoie-t-elle ce message ?',
            o: ['Pour prévenir qu\u2019elle arrivera en retard.', 'Pour annuler l\u2019atelier.', 'Pour demander qu\u2019on vienne la chercher.', 'Pour changer le lieu de l\u2019atelier.'], a: 'A',
            why: '\u00ab J\u2019aurai au moins trente minutes de retard \u00bb, and she asks the group to start without her. The workshop is not cancelled.' }
        ] },
      { title: 'Document 5', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">PISCINE MUNICIPALE \u2013 RÈGLEMENT</p><ul><li>Le bonnet de bain est obligatoire.</li><li>La douche est obligatoire avant la baignade.</li><li>Les enfants de moins de 8 ans doivent être accompagnés d\u2019un adulte dans l\u2019eau.</li></ul></div>',
        items: [
          { n: 5, lvl: 'A2', q: 'Un parent vient avec son enfant de 6 ans. Que doit-il faire ?',
            o: ['Laisser l\u2019enfant seul dans le petit bassin.', 'Aller dans l\u2019eau avec l\u2019enfant.', 'Inscrire l\u2019enfant à un cours de natation.', 'Attendre l\u2019enfant à l\u2019extérieur.'], a: 'B',
            why: 'Children under 8 \u00ab doivent être accompagnés d\u2019un adulte dans l\u2019eau \u00bb, so the parent has to be in the water too.' }
        ] },
      { title: 'Document 6', type: 'Emails',
        html: '<div class="pm-mail"><p class="pm-mh"><b>De :</b> Isabelle Gagnon, Ressources humaines<br><b>À :</b> Arjun Mehta<br><b>Objet :</b> Votre première journée chez Logistique Boréal</p><p>Bonjour Monsieur Mehta,</p><p>Nous sommes heureux de vous accueillir dans notre équipe à partir du lundi 3 février. Votre première journée commencera à 8 h 30 à la réception de notre siège social, au 250, rue Principale. Votre superviseure, Mme Nadia Roy, vous fera visiter les locaux et vous présentera à vos collègues.</p><p>La matinée sera consacrée à la formation obligatoire en santé et sécurité au travail ; prévoyez des chaussures fermées. L\u2019après-midi, vous recevrez votre ordinateur portable et vos accès informatiques.</p><p>Merci d\u2019apporter une pièce d\u2019identité avec photo ainsi qu\u2019un spécimen de chèque pour le dépôt direct de votre salaire. Le stationnement est gratuit pour les employés ; vous devrez toutefois demander une vignette à la réception.</p><p>Au plaisir de vous rencontrer,</p><p>Isabelle Gagnon<br>Ressources humaines, Logistique Boréal</p></div>',
        items: [
          { n: 6, lvl: 'B1', q: 'Quel est le but principal de ce courriel ?',
            o: ['Inviter un candidat à un entretien d\u2019embauche au siège social.', 'Demander des documents pour un contrat de location.', 'Présenter à un employé les résultats de sa formation en santé et sécurité.', 'Expliquer à un nouvel employé le déroulement de sa première journée.'], a: 'D',
            why: 'Mr Mehta is already hired (\u00ab heureux de vous accueillir dans notre équipe \u00bb); the email sets out his first day: start time, training, equipment and what to bring.' },
          { n: 7, lvl: 'B1', q: 'Que fera M. Mehta le matin de sa première journée ?',
            o: ['Il recevra son ordinateur portable.', 'Il rencontrera les clients de l\u2019entreprise.', 'Il suivra une formation en santé et sécurité.', 'Il signera son contrat de travail.'], a: 'C',
            why: '\u00ab La matinée sera consacrée à la formation obligatoire en santé et sécurité \u00bb. The computer comes in the afternoon (\u00ab l\u2019après-midi \u00bb).' },
          { n: 8, lvl: 'B1', q: 'Que doit-il faire pour pouvoir se garer ?',
            o: ['Demander une vignette à la réception.', 'Payer un abonnement mensuel.', 'Envoyer un spécimen de chèque.', 'Téléphoner à Mme Roy.'], a: 'A',
            why: 'Parking is free, but \u00ab vous devrez toutefois demander une vignette à la réception \u00bb. The void cheque (\u00ab spécimen de chèque \u00bb) is for his salary.' }
        ] },
      { title: 'Document 7', type: 'Practical information',
        html: '<div class="pm-mail"><p class="pm-nh">Cours de français gratuits pour nouveaux arrivants</p><p>Cet automne, le Centre communautaire des Rapides offre des cours de français gratuits aux résidents permanents et aux personnes qui attendent leur résidence permanente.</p><p>Les cours ont lieu deux soirs par semaine, de 18 h 30 à 21 h, ou le samedi matin pour les personnes qui travaillent le soir. Pendant les cours du samedi, un service de garde gratuit est offert aux parents.</p><p>Avant l\u2019inscription, chaque participant passe un court test oral afin d\u2019être placé dans un groupe de son niveau. Le nombre de places étant limité, il est conseillé de s\u2019inscrire avant le 15 août.</p></div>',
        items: [
          { n: 9, lvl: 'B1', q: 'Qu\u2019est-ce que le centre offre aux parents ?',
            o: ['Des cours de français pour leurs enfants.', 'Un service de garde gratuit le samedi.', 'Des cours le dimanche.', 'Un rabais pour les familles.'], a: 'B',
            why: '\u00ab Pendant les cours du samedi, un service de garde gratuit est offert aux parents. \u00bb (\u00ab service de garde \u00bb = childcare). There are no Sunday classes.' },
          { n: 10, lvl: 'B1', q: 'Pourquoi les participants passent-ils un test oral ?',
            o: ['Pour obtenir un certificat de français.', 'Pour prouver qu\u2019ils sont résidents permanents.', 'Pour être placés dans un groupe adapté à leur niveau.', 'Pour obtenir une place prioritaire.'], a: 'C',
            why: 'The test is taken \u00ab afin d\u2019être placé dans un groupe de son niveau \u00bb (\u00ab afin de \u00bb = in order to).' }
        ] },
      { title: 'Document 8', type: 'Article',
        html: '<h4 class="pm-at">Semaine de quatre jours : l\u2019essai est-il concluant ?</h4><p>Depuis un an, une quarantaine d\u2019entreprises de la région testent la semaine de travail de quatre jours, sans baisse de salaire. Le principe est simple : les employés travaillent trente-deux heures au lieu de quarante, à condition que la productivité reste stable.</p><p>Les premiers résultats sont encourageants. Selon les organisateurs de l\u2019essai, la plupart des entreprises participantes ont maintenu leur chiffre d\u2019affaires, et les absences pour maladie ont nettement diminué. Les employés, eux, disent mieux dormir et passer plus de temps en famille.</p><p>Le modèle a toutefois ses limites. Dans les hôpitaux, les commerces ou les usines, où une présence continue est indispensable, réduire le temps de travail oblige à embaucher davantage, ce qui fait grimper les coûts. Certains gestionnaires craignent aussi que la charge de travail ne se concentre sur quatre journées plus intenses, au risque d\u2019épuiser les équipes à long terme.</p><p>Pour la sociologue Marie-Ève Bastien, la vraie question n\u2019est pas de savoir si la semaine de quatre jours convient à tout le monde : \u00ab Un seul modèle d\u2019organisation du travail ne peut plus répondre à la diversité des emplois d\u2019aujourd\u2019hui. \u00bb</p>',
        items: [
          { n: 11, lvl: 'B2', q: 'Quelle condition accompagne la semaine de quatre jours testée ?',
            o: ['La productivité doit rester la même.', 'Les salaires baissent de vingt pour cent.', 'Les employés travaillent dix heures par jour.', 'Seules les grandes entreprises peuvent participer.'], a: 'A',
            why: '\u00ab À condition que la productivité reste stable. \u00bb Pay does not fall (\u00ab sans baisse de salaire \u00bb), and 32 hours over four days is 8 hours a day, not 10.' },
          { n: 12, lvl: 'B2', q: 'Quel problème l\u2019article signale-t-il pour les hôpitaux et les commerces ?',
            o: ['Les employés refusent de travailler moins, de peur de gagner moins.', 'La loi interdit ce modèle dans ces secteurs.', 'Les clients préfèrent la semaine de cinq jours.', 'Il faudrait embaucher plus de personnel, ce qui coûte plus cher.'], a: 'D',
            why: 'Where staff must always be present, \u00ab réduire le temps de travail oblige à embaucher davantage, ce qui fait grimper les coûts \u00bb (pushes costs up).' },
          { n: 13, lvl: 'B2', q: 'Que pense la sociologue Marie-Ève Bastien ?',
            o: ['La semaine de quatre jours devrait devenir obligatoire dans toutes les entreprises.', 'Les différents emplois ont besoin de modes d\u2019organisation différents.', 'La semaine de cinq jours reste le meilleur modèle.', 'Il faut attendre d\u2019autres études avant de décider.'], a: 'B',
            why: '\u00ab Un seul modèle\u2026 ne peut plus répondre à la diversité des emplois \u00bb: one model cannot suit every kind of job, so different jobs need different arrangements.' }
        ] },
      { title: 'Document 9', type: 'Opinion text',
        html: '<h4 class="pm-at">Lettre d\u2019opinion \u2013 Le jour où l\u2019école a éteint les téléphones</h4><p>Depuis la rentrée, l\u2019école secondaire de mon fils interdit les téléphones cellulaires, y compris pendant les pauses. Quand la mesure a été annoncée, j\u2019étais sceptique : à l\u2019heure où tout passe par le numérique, priver les adolescents de leur téléphone me semblait aussi vain que de vouloir arrêter la marée.</p><p>Je dois admettre que je me trompais. En quelques semaines, la cour de l\u2019école a retrouvé ses ballons et ses conversations. Mon fils, qui rentrait autrefois épuisé et irritable, me parle maintenant de ses amis plutôt que des vidéos qu\u2019il a regardées. Ses enseignants remarquent aussi que les élèves sont plus attentifs en classe.</p><p>On objectera que les jeunes doivent apprendre à gérer eux-mêmes leur temps d\u2019écran. J\u2019en conviens, mais cet apprentissage est impossible quand la tentation est permanente. On n\u2019apprend pas à nager en se jetant dans un torrent. Le rôle de l\u2019école n\u2019est pas de diaboliser la technologie, mais d\u2019offrir un lieu où l\u2019attention redevient possible.</p><p><i>Nathalie Dubé, Sherbrooke</i></p>',
        items: [
          { n: 14, lvl: 'B2', q: 'Quelle a été la première réaction de l\u2019auteure face à l\u2019interdiction ?',
            o: ['Elle l\u2019a approuvée immédiatement.', 'Elle la trouvait trop tardive.', 'Elle a demandé une exception pour son fils.', 'Elle doutait de son utilité.'], a: 'D',
            why: '\u00ab J\u2019étais sceptique \u00bb: taking phones away seemed to her \u00ab aussi vain que de vouloir arrêter la marée \u00bb (as pointless as trying to stop the tide). She changed her mind later.' },
          { n: 15, lvl: 'B2', q: 'Que veut montrer l\u2019auteure avec la phrase \u00ab On n\u2019apprend pas à nager en se jetant dans un torrent \u00bb ?',
            o: ['On apprend mieux à se contrôler dans un cadre protégé, sans tentation permanente.', 'Les élèves devraient faire plus de sport.', 'La technologie est dangereuse et devrait être interdite partout, pas seulement à l\u2019école.', 'Les jeunes apprennent mieux à gérer leur temps d\u2019écran seuls, par leur propre expérience.'], a: 'A',
            why: 'The image means you learn a skill somewhere safe first. She agrees teenagers must learn to manage screen time, but \u00ab cet apprentissage est impossible quand la tentation est permanente \u00bb. She also says school should not \u00ab diaboliser la technologie \u00bb, so C is wrong.' }
        ] }
    ]
  },

  ee: {
    time: 2700,
    t1: { label: 'Task 1', min: 60, max: 120, mins: 15,
      prompt: '<p>Vous venez d\u2019emménager dans un nouvel appartement. Samedi soir, vous organisez une petite fête pour célébrer votre arrivée.</p><p>Écrivez un message à vos voisins pour :</p><ul><li>vous présenter ;</li><li>vous excuser à l\u2019avance pour le bruit ;</li><li>les inviter et leur donner les informations utiles (heure, lieu, ce qu\u2019ils peuvent apporter).</li></ul><p><b>60 à 120 mots.</b></p>',
      matches: 'Closest to TCF Canada Writing Task 1 (a practical message of 60 to 120 words). TEF Canada\u2019s first writing task is different: there you continue a short news story.' },
    t2: { label: 'Task 2', min: 120, max: 180, mins: 30,
      prompt: '<p>Dans votre ville, la mairie propose de transformer la principale rue commerçante du centre-ville en zone piétonne : les voitures ne pourront plus y circuler.</p><p>Vous écrivez au journal local pour donner votre opinion sur ce projet. Présentez au moins deux arguments précis et illustrez-les par des exemples.</p><p><b>120 à 180 mots.</b></p>',
      matches: 'Like TCF Canada Writing Task 3 and TEF Canada Writing Section B, you take a position and argue for it. TEF Canada Section B asks for a longer text than this.' }
  },

  eo: {
    t1: { label: 'Task 1', title: 'Obtenir des informations', prep: 60, speak: 180,
      card: '<p class="pm-nh">ATELIERS DE CUISINE DU MONDE</p><p>Centre culturel de l\u2019Érable</p><p>Cuisine indienne, mexicaine, libanaise\u2026<br>Petits groupes \u2013 débutants bienvenus</p><p><b>Inscriptions ouvertes !</b></p>',
      task: 'Vous avez vu cette annonce et vous êtes intéressé(e). Vous téléphonez au centre culturel pour obtenir des informations. Posez une dizaine de questions (dates, horaires, prix, durée, niveau, matériel\u2026).',
      help: 'Role-play. In the real exam the examiner answers each question. Here, ask your questions one after another, imagine the answers, and keep the conversation natural: greet, explain why you are calling, use \u00ab vous \u00bb, and thank the person at the end. Aim for 8 to 10 different questions.',
      open: "Centre culturel de l'Érable, bonjour ! Je vous écoute.",
      matches: 'Matches TEF Canada Speaking Section A (obtenir des informations) and TCF Canada Speaking Task 2 (exercice en interaction).' },
    t2: { label: 'Task 2', title: 'Donner son opinion et la défendre', prep: 60, speak: 150, reply: 90,
      topic: '\u00ab Le télétravail devrait être un droit pour tous les employés dont le poste le permet. \u00bb',
      task: 'Êtes-vous d\u2019accord ? Donnez votre opinion et défendez-la avec des arguments et des exemples.',
      help: 'Speak for up to 2\u00bd minutes. The examiner will then challenge you, and you have up to 1\u00bd minutes to defend your view.',
      open: "Je vous écoute. Qu'en pensez-vous ?",
      push: "Je ne suis pas tout à fait convaincu. Que répondriez-vous à quelqu'un qui pense exactement le contraire ? Donnez-moi un exemple concret.",
      matches: 'Matches TCF Canada Speaking Task 3 (exprimer un point de vue) and TEF Canada Speaking Section B (convaincre).' }
  }
};
