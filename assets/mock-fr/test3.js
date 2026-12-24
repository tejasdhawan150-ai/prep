/* PrepEve French practice test 3 (TEF Canada / TCF Canada style). Original content written for PrepEve.
   All people, places, companies and figures are fictional.
   Listening scripts are data: each line is [voice, speaker, text], voice F = female, M = male.
   Recorded audio: set `audio` to a folder (for example '/assets/mock-fr/audio/test3/') holding
   co-intro.mp3 and one file per recording named after its id (co01.mp3 ... co10.mp3, each including
   the "Document N" announcement). Any file that is missing falls back to browser speech. */
window.PE_TEST = {
  id: 'fr3',
  title: 'French Practice Test 3 (TEF & TCF Canada)',
  audio: '/assets/mock-fr/audio/t3/',

  co: {
    intro: "Épreuve de compréhension orale. Vous allez entendre dix documents. Chaque document est diffusé une seule fois. Lisez les questions, écoutez le document, puis choisissez la bonne réponse.",
    clips: [
      { id: 'co01', title: 'Document 1', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A voicemail message.',
        script: [['F', 'Hélène Roy', "Bonjour, monsieur Costa. Hélène Roy, de la boulangerie Dubois. Nous avons bien reçu votre CV et nous aimerions vous rencontrer. Êtes-vous libre mardi ou mercredi matin pour un entretien ? Le poste commence en juin, avec une semaine de formation. Merci de me rappeler avant ce soir. Au revoir !"]],
        items: [
          { n: 1, lvl: 'A2', q: 'Que propose Hélène Roy à monsieur Costa ?',
            o: ['De commencer à travailler mardi.', 'De lui envoyer son CV.', 'De suivre une formation cette semaine.', 'De venir passer un entretien.'], a: 'D',
            why: 'She wants to meet him « mardi ou mercredi matin pour un entretien » (a job interview). She already has his CV, and the job and training only start « en juin ».' }
        ] },
      { id: 'co02', title: 'Document 2', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A guide talks to a group of tourists.',
        script: [['M', 'Guide', "Mesdames et messieurs, nous voici au Vieux-Port. Vous avez une heure de temps libre pour vous promener ou prendre un café. L'autocar repartira d'ici même à seize heures. Ce soir, le repas est prévu à l'hôtel."]],
        items: [
          { n: 2, lvl: 'A2', q: 'Que doivent faire les touristes à seize heures ?',
            o: ['Prendre un café avec le guide.', 'Être de retour à l’autocar.', 'Commencer la visite du port.', 'Aller manger à l’hôtel.'], a: 'B',
            why: '« L’autocar repartira d’ici même à seize heures », so everyone must be back at the coach by then. The walk and the coffee are before, and the meal is « ce soir ».' }
        ] },
      { id: 'co03', title: 'Document 3', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'Two friends talk.',
        script: [
          ['F', 'Amie', "Tu as l'air fatigué. C'est le travail ?"],
          ['M', 'Ami', "Non, au travail, tout va bien. C'est mon voisin : il joue de la guitare jusqu'à minuit !"],
          ['F', 'Amie', "Tu lui en as parlé ?"],
          ['M', 'Ami', "Pas encore. Il est très gentil, alors je n'ose pas."]],
        items: [
          { n: 3, lvl: 'A2', q: 'Pourquoi l’homme est-il fatigué ?',
            o: ['Il a trop de travail.', 'Il joue de la musique le soir.', 'Son voisin l’empêche de dormir.', 'Il s’est disputé avec son voisin.'], a: 'C',
            why: 'His neighbour « joue de la guitare jusqu’à minuit ». Work is fine, and he has not talked to the neighbour yet (« je n’ose pas » = I don’t dare).' }
        ] },
      { id: 'co04', title: 'Document 4', type: 'Short messages', acc: 'CA', read: 10, answer: 8,
        intro: 'A recorded phone menu.',
        script: [['F', 'Message enregistré', "Vous êtes bien à l'aréna municipal de Baie-Claire. Pour connaître l'horaire de patinage, appuyez sur le un. Pour inscrire un enfant à un cours, appuyez sur le deux. Pour un objet perdu, appuyez sur le trois. Pour toute autre question, restez en ligne. Nos bureaux ferment à seize heures."]],
        items: [
          { n: 4, lvl: 'A2', q: 'Vous avez oublié vos gants à l’aréna. Que devez-vous faire ?',
            o: ['Appuyer sur le trois.', 'Appuyer sur le deux.', 'Rester en ligne.', 'Rappeler après seize heures.'], a: 'A',
            why: 'Forgotten gloves are « un objet perdu » (a lost item), so you press three. You stay on the line only « pour toute autre question ».' }
        ] },
      { id: 'co05', title: 'Document 5', type: 'Short messages', acc: 'FR', read: 10, answer: 8,
        intro: 'A voicemail from a neighbour.',
        script: [['M', 'Thomas', "Bonsoir Inès, c'est Thomas, ton voisin. Le facteur est passé pendant ton absence, et j'ai pris ton colis. Pas besoin d'aller à la poste, donc ! Ce soir, je vais au cinéma, mais demain matin, je suis chez moi jusqu'à midi. Tu peux passer quand tu veux."]],
        items: [
          { n: 5, lvl: 'A2', q: 'Que peut faire Inès demain matin ?',
            o: ['Attendre le facteur.', 'Aller à la poste.', 'Aller au cinéma avec Thomas.', 'Passer prendre son colis.'], a: 'D',
            why: 'Thomas has the parcel (« j’ai pris ton colis ») and is at home « demain matin… jusqu’à midi ». He says there is « pas besoin d’aller à la poste ».' }
        ] },
      { id: 'co06', title: 'Document 6', type: 'Conversations', acc: 'CA', read: 15, answer: 12,
        intro: 'A conversation at a sports centre.',
        script: [
          ['M', 'Client', "Bonjour, j'aimerais m'inscrire au centre sportif. Comment ça fonctionne ?"],
          ['F', 'Employée', "Vous avez le choix entre l'abonnement annuel, à quarante dollars par mois, et la carte de dix séances, à cent dix dollars, valable six mois."],
          ['M', 'Client', "Pour mon travail, je pars souvent deux ou trois semaines de suite."],
          ['F', 'Employée', "Dans ce cas, je vous conseille la carte : vous ne payez que lorsque vous venez."],
          ['M', 'Client', "Oui, c'est plus logique. Est-ce que la piscine est comprise ?"],
          ['F', 'Employée', "Oui, et la salle de musculation aussi. Seuls les cours de yoga sont en supplément."],
          ['M', 'Client', "Le yoga, ce n'est pas pour moi. Je peux commencer tout de suite ?"],
          ['F', 'Employée', "Bien sûr. Si vous n'avez pas de serviette, nous en louons."],
          ['M', 'Client', "J'en ai une, merci. Par contre, j'ai oublié mon cadenas."],
          ['F', 'Employée', "Pas de souci, nous en vendons ici, à l'accueil."]],
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi l’homme choisit-il la carte de dix séances ?',
            o: ['Parce qu’elle est valable toute l’année.', 'Parce qu’il préfère d’abord essayer le centre.', 'Parce qu’il est souvent en déplacement.', 'Parce qu’elle comprend les cours de yoga.'], a: 'C',
            why: 'He says « je pars souvent deux ou trois semaines de suite » for work, so with the card he pays only when he comes. The card is valid for six months and yoga costs extra.' },
          { n: 7, lvl: 'B1', q: 'Que va-t-il sans doute acheter à l’accueil ?',
            o: ['Un cadenas.', 'Une serviette.', 'Un maillot de bain.', 'Un cours de yoga.'], a: 'A',
            why: 'He says « j’ai oublié mon cadenas » (padlock) and she answers « nous en vendons ici ». He already has a towel and does not want yoga.' }
        ] },
      { id: 'co07', title: 'Document 7', type: 'Conversations', acc: 'FR', read: 15, answer: 12,
        intro: 'Two colleagues talk about their journey to work.',
        script: [
          ['F', 'Nadia', "Paul, tu habites toujours près du pont ? Avec les travaux, je mets plus d'une heure pour venir en bus. Ça te dirait, le covoiturage ?"],
          ['M', 'Paul', "Avec plaisir ! Mais moi, je commence à huit heures, pas à neuf."],
          ['F', 'Nadia', "J'en ai parlé à la directrice : je peux commencer plus tôt. En plus, je finirai à temps pour aller chercher ma fille à la garderie."],
          ['M', 'Paul', "Parfait. On prend chacun notre voiture une semaine sur deux ?"],
          ['F', 'Nadia', "La mienne est en réparation jusqu'à la fin du mois. On pourrait prendre la tienne pour commencer, et je m'occuperais de l'essence."],
          ['M', 'Paul', "Ça me va. Je passe te prendre lundi, à sept heures et quart."]],
        items: [
          { n: 8, lvl: 'B1', q: 'Qu’est-ce que Nadia va changer pour voyager avec Paul ?',
            o: ['La garderie de sa fille.', 'Son lieu de travail.', 'Sa voiture.', 'Ses horaires.'], a: 'D',
            why: 'Paul starts at eight, not nine, and Nadia says « je peux commencer plus tôt ». The childcare centre stays the same; she will just finish in time to collect her daughter.' },
          { n: 9, lvl: 'B1', q: 'Comment vont-ils s’organiser au début ?',
            o: ['Ils prendront chacun leur voiture une semaine sur deux.', 'Paul conduira et Nadia paiera l’essence.', 'Nadia conduira et Paul paiera l’essence.', 'Ils iront ensemble au travail en bus.'], a: 'B',
            why: 'Nadia’s car is being repaired, so they take Paul’s (« la tienne pour commencer ») and she says « je m’occuperais de l’essence ». Option A was Paul’s first idea.' }
        ] },
      { id: 'co08', title: 'Document 8', type: 'Announcements', acc: 'CA', read: 12, answer: 10,
        intro: 'An announcement in a supermarket.',
        script: [['F', 'Annonce', "Avis à notre clientèle. Nous rappelons les pots de sauce tomate Tante Adèle vendus entre le trois et le dix octobre, car ils peuvent contenir des morceaux de plastique. Si vous avez ce produit à la maison, ne le consommez pas. Rapportez-le au service à la clientèle, même si le pot est ouvert : nous vous rendrons votre argent. Le ticket de caisse n'est pas nécessaire."]],
        items: [
          { n: 10, lvl: 'B1', q: 'Que doivent faire les clients qui ont acheté cette sauce ?',
            o: ['La jeter à la poubelle.', 'L’échanger contre un autre produit.', 'La rapporter pour être remboursés.', 'Retrouver leur ticket de caisse.'], a: 'C',
            why: '« Rapportez-le au service à la clientèle… nous vous rendrons votre argent »: you get your money back, not another product. The receipt « n’est pas nécessaire ».' }
        ] },
      { id: 'co09', title: 'Document 9', type: 'News report', acc: 'CA', read: 20, answer: 15,
        intro: 'A radio news report.',
        script: [['F', 'Journaliste', "Quand le dernier magasin de Saint-Aubin-des-Caps a annoncé sa fermeture, les six cents habitants se sont retrouvés à quarante kilomètres du premier supermarché. Plutôt que d'attendre un repreneur, deux cents familles ont mis chacune cent dollars dans une coopérative et ont racheté le commerce. Une gérante est salariée ; pour le reste, les membres remplissent les rayons et tiennent la caisse à tour de rôle. Les prix sont un peu plus élevés qu'en ville, reconnaît la gérante, Odile Arsenault, et certains font encore leurs grosses courses ailleurs. Mais le magasin a installé une machine à café et trois tables, qui sont rarement libres. On croyait sauver une épicerie, dit-elle. En réalité, on a rendu au village sa place publique."]],
        items: [
          { n: 11, lvl: 'B2', q: 'Comment les habitants ont-ils sauvé leur magasin ?',
            o: ['Ils ont trouvé un nouveau propriétaire en ville.', 'Ils l’ont acheté ensemble et y travaillent eux-mêmes.', 'Ils ont persuadé la mairie de le financer.', 'Ils ont promis d’y faire toutes leurs courses.'], a: 'B',
            why: 'Two hundred families « ont racheté le commerce » and the members work there « à tour de rôle ». They did not wait for « un repreneur » (a buyer), and some still shop elsewhere.' },
          { n: 12, lvl: 'B2', q: 'Que veut dire la gérante à la fin du reportage ?',
            o: ['Le café rapporte plus d’argent que l’épicerie.', 'Les clients viennent d’abord pour les prix.', 'Le village devrait aménager une nouvelle place.', 'Le magasin est devenu un lieu de rencontre.'], a: 'D',
            why: 'The tables are « rarement libres » and the shop « a rendu au village sa place publique »: people now meet there. Prices are actually a little higher than in town.' }
        ] },
      { id: 'co10', title: 'Document 10', type: 'Interview', acc: 'FR', read: 25, answer: 18,
        intro: 'A radio interview with a psychologist.',
        script: [
          ['F', 'Journaliste', "Monsieur Benali, vous êtes psychologue. Remettre les choses à plus tard, au fond, est-ce que ce n'est pas de la paresse ?"],
          ['M', 'Psychologue', "Pas du tout. Le paresseux ne fait rien et s'en porte très bien. Celui qui procrastine, au contraire, s'active : il range son bureau, il répond à ses courriels, il fait tout, sauf la tâche qui l'angoisse. Ce n'est pas le travail qu'il fuit, c'est l'ennui, le doute ou la peur d'être jugé."],
          ['F', 'Journaliste', "Pourtant, beaucoup de gens affirment qu'ils travaillent mieux sous pression."],
          ['M', 'Psychologue', "C'est ce qu'ils se racontent. Ils gardent en tête la seule fois où tout s'est bien terminé, et ils oublient les nuits blanches et les erreurs qu'ils n'ont pas eu le temps de corriger. La pression fait travailler plus vite, rarement mieux."],
          ['F', 'Journaliste', "Alors, comment s'en sortir ?"],
          ['M', 'Psychologue', "Sûrement pas en se traitant d'incapable ! Plus on se sent coupable, plus la tâche fait peur, et plus on la repousse. Mieux vaut se donner un objectif ridiculement petit : ouvrir le document, écrire une phrase. Une fois qu'on est lancé, on continue presque malgré soi."]],
        items: [
          { n: 13, lvl: 'B2', q: 'Selon le psychologue, pourquoi repousse-t-on une tâche ?',
            o: ['Pour éviter un sentiment désagréable.', 'Pour profiter de son temps libre.', 'Pour finir d’abord les tâches urgentes.', 'Pour mieux préparer son travail.'], a: 'A',
            why: 'It is not the work people run away from, but « l’ennui, le doute ou la peur d’être jugé ». They stay busy with other things, but not because these are urgent.' },
          { n: 14, lvl: 'B2', q: 'Que pense-t-il des gens qui disent mieux travailler sous pression ?',
            o: ['Ils font moins d’erreurs que les autres.', 'Ils ne se souviennent que des réussites.', 'Ils ont appris à contrôler leur peur.', 'Ils devraient travailler plus souvent la nuit.'], a: 'B',
            why: 'They remember « la seule fois où tout s’est bien terminé » and forget the sleepless nights and the mistakes. « C’est ce qu’ils se racontent » shows he does not believe them.' },
          { n: 15, lvl: 'B2', q: 'Que conseille-t-il à ceux qui veulent s’en sortir ?',
            o: ['Être plus sévères envers eux-mêmes.', 'Se fixer des objectifs ambitieux.', 'Commencer par une étape minuscule.', 'Attendre le bon moment pour se lancer.'], a: 'C',
            why: 'He suggests « un objectif ridiculement petit », such as writing one sentence. Calling yourself useless makes it worse: « plus on se sent coupable… plus on la repousse ».' }
        ] }
    ]
  },

  ce: {
    time: 1500,
    docs: [
      { title: 'Document 1', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">AVIS AUX PATIENTS</p><p>À partir du 2 juin, la clinique de la docteure Lam vous accueillera au 48, rue Champlain, au-dessus de la pharmacie.</p><p>Le numéro de téléphone et les heures d’ouverture ne changent pas. Les rendez-vous déjà pris sont maintenus.</p></div>',
        items: [
          { n: 1, lvl: 'A2', q: 'Que doit faire un patient qui a déjà rendez-vous le 5 juin ?',
            o: ['Se présenter à la nouvelle adresse.', 'Prendre un autre rendez-vous.', 'Appeler le nouveau numéro.', 'S’inscrire à la pharmacie.'], a: 'A',
            why: 'From 2 June the clinic is « au 48, rue Champlain ». Appointments « sont maintenus » (they stay as they are) and the phone number does not change.' }
        ] },
      { title: 'Document 2', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">À DONNER</p><p>Canapé gris, trois places, propre et très confortable. Il est lourd : venez à deux !</p><p>Je déménage dans un studio, donc le canapé doit partir avant samedi.</p><p>Hugo, appartement 6</p></div>',
        items: [
          { n: 2, lvl: 'A2', q: 'Pourquoi Hugo donne-t-il son canapé ?',
            o: ['Il en a acheté un neuf.', 'Le canapé est en mauvais état.', 'Il change de logement.', 'Le canapé n’est pas confortable.'], a: 'C',
            why: 'He writes « Je déménage dans un studio » (I am moving to a one-room flat). The sofa is « propre et très confortable », so B and D are wrong.' }
        ] },
      { title: 'Document 3', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">CAFÉ DU COIN – CARTE DE FIDÉLITÉ</p><p>Pour chaque boisson chaude achetée, vous recevez un timbre. Après neuf timbres, la dixième boisson chaude est gratuite.</p><p>Les boissons froides et les pâtisseries ne donnent pas droit à un timbre.</p><p>Carte valable un an dans nos trois cafés. Une seule carte par personne.</p></div>',
        items: [
          { n: 3, lvl: 'A2', q: 'Comment peut-on obtenir un timbre ?',
            o: ['En achetant un jus de fruits froid.', 'En commandant un thé.', 'En mangeant une pâtisserie.', 'En demandant une deuxième carte.'], a: 'B',
            why: 'You get a stamp « pour chaque boisson chaude achetée », and tea is a hot drink. Cold drinks and cakes « ne donnent pas droit à un timbre ».' }
        ] },
      { title: 'Document 4', type: 'Notices and short texts',
        html: '<div class="pm-notice pm-sms"><p class="pm-nh">Message texte</p><p>Bonjour Kevin, c’est ta tante Rosa. Mon ordinateur affiche un message bizarre. Je l’ai éteint et rallumé, mais ça ne marche toujours pas. Tu pourrais passer ce soir ? Je ferai des crêpes !</p></div>',
        items: [
          { n: 4, lvl: 'A2', q: 'Pourquoi Rosa écrit-elle à Kevin ?',
            o: ['Elle veut acheter un ordinateur.', 'Elle veut lui emprunter son ordinateur.', 'Elle veut fêter son anniversaire.', 'Elle a besoin de son aide.'], a: 'D',
            why: 'Her computer has a problem and « ça ne marche toujours pas », so she asks « Tu pourrais passer ce soir ? ». The pancakes are only to thank him.' }
        ] },
      { title: 'Document 5', type: 'Notices and short texts',
        html: '<div class="pm-notice"><p class="pm-nh">PARC À CHIENS – RÈGLEMENT</p><ul><li>Fermez la porte derrière vous.</li><li>Maximum de deux chiens par personne. La laisse n’est pas obligatoire.</li><li>La nourriture est interdite à l’intérieur du parc.</li></ul></div>',
        items: [
          { n: 5, lvl: 'A2', q: 'M. Paré arrive avec deux chiens et un sandwich. Que doit-il faire avant d’entrer ?',
            o: ['Mettre ses chiens en laisse.', 'Laisser un chien à la maison.', 'Finir de manger.', 'Demander une autorisation.'], a: 'C',
            why: '« La nourriture est interdite à l’intérieur du parc », so he must finish his sandwich outside. Two dogs are allowed and the lead « n’est pas obligatoire ».' }
        ] },
      { title: 'Document 6', type: 'Emails',
        html: '<div class="pm-mail"><p class="pm-mh"><b>De :</b> Sylvie Poirier, Chalets du Lac-Clair<br><b>À :</b> Amina Khelifi<br><b>Objet :</b> Votre séjour du 12 au 15 septembre</p><p>Bonjour Madame Khelifi,</p><p>Nous avons bien reçu votre paiement. Le chalet Le Bouleau, pour quatre personnes, est donc réservé à votre nom du vendredi 12 au lundi 15 septembre.</p><p>Vous pourrez vous installer à partir de 16 h. Le bureau ferme à 18 h ; si vous pensez arriver plus tard, prévenez-nous, et nous laisserons les clés dans une boîte à code près de l’entrée.</p><p>Les draps et les serviettes sont fournis, et la cuisine est entièrement équipée. En revanche, le magasin le plus proche est à 25 kilomètres : pensez à faire vos courses avant de prendre la route. Sachez aussi que les téléphones captent mal au bord du lac.</p><p>Le jour du départ, merci de quitter le chalet avant 11 h. Notre équipe se charge du ménage.</p><p>Au plaisir de vous accueillir,</p><p>Sylvie Poirier</p></div>',
        items: [
          { n: 6, lvl: 'B1', q: 'Pourquoi Sylvie Poirier écrit-elle à Mme Khelifi ?',
            o: ['Pour lui demander le paiement d’un séjour.', 'Pour confirmer une location et donner des consignes.', 'Pour lui proposer de nouvelles dates de vacances.', 'Pour répondre à une plainte au sujet d’un chalet.'], a: 'B',
            why: 'The chalet « est donc réservé à votre nom », and the rest explains arrival, keys, food and departure. The payment has already been received.' },
          { n: 7, lvl: 'B1', q: 'Que doit faire Mme Khelifi si elle pense arriver à 20 h ?',
            o: ['Avertir le bureau.', 'Payer un supplément.', 'Attendre le lendemain matin.', 'Prendre les clés au magasin.'], a: 'A',
            why: 'The office closes at 6 p.m.: « si vous pensez arriver plus tard, prévenez-nous » (let us know). The keys will then be in a box near the entrance.' },
          { n: 8, lvl: 'B1', q: 'Qu’est-ce que les clients doivent apporter ?',
            o: ['Des draps.', 'Des serviettes.', 'Des casseroles.', 'Des provisions.'], a: 'D',
            why: 'The nearest shop is 25 km away, so « pensez à faire vos courses avant de prendre la route ». Sheets, towels and an « entièrement équipée » kitchen are provided.' }
        ] },
      { title: 'Document 7', type: 'Practical information',
        html: '<div class="pm-mail"><p class="pm-nh">Empruntez votre matériel de plein air !</p><p>Skis, raquettes et patins l’hiver, tentes et sacs de couchage l’été : la Maison des loisirs de Montjoie prête gratuitement du matériel à tous les résidents.</p><p>La durée du prêt est de sept jours. Vous pouvez la prolonger une fois, si personne d’autre n’attend le matériel. Un dépôt de 40 $ est demandé ; nous vous le rendons quand vous rapportez le matériel. En cas de retard, nous en gardons la moitié.</p><p>Pour emprunter, présentez-vous au comptoir avec une preuve d’adresse. Vous pouvez aussi envoyer quelqu’un à votre place, sauf pour les skis et les patins, car il est important de les essayer.</p></div>',
        items: [
          { n: 9, lvl: 'B1', q: 'Dans quel cas perd-on une partie du dépôt ?',
            o: ['Quand on demande de prolonger le prêt.', 'Quand on annule sa réservation.', 'Quand on rapporte le matériel trop tard.', 'Quand on envoie quelqu’un à sa place.'], a: 'C',
            why: '« En cas de retard, nous en gardons la moitié » (en = of the deposit). Extending the loan once and sending someone else are both allowed.' },
          { n: 10, lvl: 'B1', q: 'Pourquoi faut-il venir en personne pour emprunter des patins ?',
            o: ['Pour montrer qu’on sait déjà patiner.', 'Pour payer le dépôt.', 'Pour prouver son identité.', 'Pour vérifier qu’ils sont à sa taille.'], a: 'D',
            why: 'You can send someone else for the other items, but not for skis and skates, « car il est important de les essayer » (to try them on).' }
        ] },
      { title: 'Document 8', type: 'Article',
        html: '<h4 class="pm-at">Bureaux partagés : quand plus personne n’a sa place</h4><p>Chez l’assureur Clairval, les photos de famille ont disparu des bureaux. Depuis le printemps, aucun des trois cents employés n’a plus de place attitrée : le matin, chacun s’installe là où il trouve une table libre.</p><p>Pour la direction, le calcul est simple. À cause du télétravail, un bureau sur deux restait vide. En supprimant les places fixes, l’entreprise a pu quitter deux étages sur cinq. Elle espérait aussi que le hasard ferait naître des conversations entre des services qui ne se parlaient jamais.</p><p>Sur ce dernier point, le bilan est décevant. Les membres d’une même équipe arrivent de plus en plus tôt pour s’asseoir ensemble, et les vieilles habitudes sont vite revenues. « On m’avait promis la liberté, soupire Karine, comptable. En fait, je commence chaque journée par une chasse au trésor. »</p><p>L’ergonome Philippe Tran ne condamne pas la formule pour autant. Selon lui, elle peut convenir aux gens qui sont souvent sur la route, à condition que l’on consulte les employés avant de déplacer les meubles. « Trop d’entreprises annoncent une révolution, dit-il, alors qu’elles veulent surtout payer moins de loyer. »</p>',
        items: [
          { n: 11, lvl: 'B2', q: 'Quel objectif de la direction n’a pas été atteint ?',
            o: ['Occuper moins d’étages.', 'Rapprocher les différents services.', 'Développer le télétravail.', 'Faire venir les employés plus tôt.'], a: 'B',
            why: 'The company hoped for conversations « entre des services qui ne se parlaient jamais », but « sur ce dernier point, le bilan est décevant »: teams still sit together. It did give up two floors out of five.' },
          { n: 12, lvl: 'B2', q: 'De quoi Karine se plaint-elle ?',
            o: ['Elle perd du temps à chercher une place.', 'Elle ne peut plus travailler chez elle.', 'Elle égare souvent ses affaires.', 'Elle doit partager son bureau avec une collègue.'], a: 'A',
            why: 'She starts each day with « une chasse au trésor » (a treasure hunt): she has to look for a free table. « On m’avait promis la liberté » shows she is disappointed.' },
          { n: 13, lvl: 'B2', q: 'Que reproche Philippe Tran à certaines entreprises ?',
            o: ['De refuser les nouvelles formes d’organisation.', 'De demander trop souvent l’avis des employés.', 'De cacher leurs vraies raisons.', 'De ne pas acheter de meubles adaptés.'], a: 'C',
            why: 'They « annoncent une révolution… alors qu’elles veulent surtout payer moins de loyer »: they hide the real reason. He wants employees to be consulted, so B is the opposite of his view.' }
        ] },
      { title: 'Document 9', type: 'Opinion text',
        html: '<h4 class="pm-at">Lettre d’opinion – Rendez-nous nos bancs !</h4><p>Le banc de la rue des Tilleuls n’était pas beau. Il grinçait, et sa peinture verte restait parfois sur les manteaux. Quand la ville l’a enlevé, en avril, j’ai à peine tourné la tête. On nous promettait un trottoir plus large, et l’échange me paraissait raisonnable.</p><p>Il m’a fallu une entorse à la cheville pour ouvrir les yeux. Entre la pharmacie et chez moi, il n’y a plus un seul endroit où s’asseoir. J’ai alors pensé à M. Fortin, mon voisin de 84 ans, qui ne sort presque plus. Je le croyais fatigué ; il lui manquait simplement une étape.</p><p>On me répondra que les bancs coûtent cher à entretenir et qu’ils attirent des jeunes bruyants. C’est possible. Mais une ville où l’on ne peut s’asseoir qu’en commandant un café n’est plus tout à fait une ville : c’est un centre commercial sans toit.</p><p><i>Étienne Morel, Trois-Rivières</i></p>',
        items: [
          { n: 14, lvl: 'B2', q: 'Qu’est-ce qui a fait changer l’auteur d’avis ?',
            o: ['Le mauvais état des trottoirs.', 'Une blessure qui l’a gêné pour marcher.', 'Une conversation avec son voisin.', 'Le prix des nouveaux aménagements.'], a: 'B',
            why: '« Il m’a fallu une entorse à la cheville pour ouvrir les yeux »: a sprained ankle made him see the problem. He thought about Mr Fortin afterwards, but they did not talk.' },
          { n: 15, lvl: 'B2', q: 'Que critique l’auteur à la fin de sa lettre ?',
            o: ['Le bruit que font les jeunes dans la rue.', 'La construction d’un centre commercial.', 'Les travaux trop longs dans son quartier.', 'Une ville où il faut payer pour se reposer.'], a: 'D',
            why: 'A town where you can sit « qu’en commandant un café » is only « un centre commercial sans toit ». The shopping centre is an image, not a real project, and noisy young people are his opponents’ argument.' }
        ] }
    ]
  },

  ee: {
    time: 2700,
    t1: { label: 'Task 1', min: 60, max: 120, mins: 15,
      prompt: '<p>Vous suivez un cours du soir. La semaine prochaine, vous serez absent(e) deux fois, et vous deviez présenter un exposé avec un autre élève pendant l’un de ces cours.</p><p>Écrivez un courriel à votre professeur(e) pour :</p><ul><li>annoncer votre absence et en expliquer la raison ;</li><li>proposer une solution pour l’exposé ;</li><li>demander ce que vous devez faire pour rattraper les cours.</li></ul><p><b>60 à 120 mots.</b></p>',
      matches: 'Closest to TCF Canada Writing Task 1 (a practical message of 60 to 120 words). TEF Canada’s first writing task is different: there you continue a short news story.' },
    t2: { label: 'Task 2', min: 120, max: 180, mins: 30,
      prompt: '<p>L’école primaire de votre quartier envisage de supprimer les devoirs à la maison. Avant de prendre sa décision, la direction invite les parents et les voisins à s’exprimer dans le journal de l’école.</p><p>Écrivez un texte pour donner votre opinion sur cette idée. Présentez au moins deux arguments précis et illustrez-les par des exemples.</p><p><b>120 à 180 mots.</b></p>',
      matches: 'Like TCF Canada Writing Task 3 and TEF Canada Writing Section B, you take a position and argue for it. TEF Canada Section B asks for a longer text than this.' }
  },

  eo: {
    t1: { label: 'Task 1', title: 'Obtenir des informations', prep: 60, speak: 180,
      card: '<p class="pm-nh">MARCHEZ, RESPIREZ, DÉCOUVREZ !</p><p>Club de randonnée Les Grands Pas</p><p>Sorties guidées en forêt et en montagne<br>Pour adultes et familles – tous les niveaux</p><p><b>Nouveaux membres bienvenus toute l’année</b></p>',
      task: 'Vous avez vu cette annonce et vous êtes intéressé(e). Vous téléphonez au club pour obtenir des informations. Posez une dizaine de questions (lieux, jours, durée, difficulté, transport, prix, équipement…).',
      help: 'Role-play. In the real exam the examiner answers each question. Here, ask your questions one after another, imagine the answers, and keep the conversation natural: greet, explain why you are calling, use « vous », and thank the person at the end. Aim for 8 to 10 different questions.',
      open: "Club de randonnée Les Grands Pas, bonjour ! Que puis-je faire pour vous ?",
      matches: 'Matches TEF Canada Speaking Section A (obtenir des informations) and TCF Canada Speaking Task 2 (exercice en interaction).' },
    t2: { label: 'Task 2', title: 'Donner son opinion et la défendre', prep: 60, speak: 150, reply: 90,
      topic: '« Il vaut mieux louer son logement que de l’acheter. »',
      task: 'Êtes-vous d’accord ? Donnez votre opinion et défendez-la avec des arguments et des exemples.',
      help: 'Speak for up to 2½ minutes. The examiner will then challenge you, and you have up to 1½ minutes to defend your view.',
      open: "Je vous écoute. Qu'en pensez-vous ?",
      push: "Vos arguments sont intéressants, mais je connais des gens qui pensent le contraire. Que leur diriez-vous pour les faire changer d'avis ? Donnez-moi un exemple précis.",
      matches: 'Matches TCF Canada Speaking Task 3 (exprimer un point de vue) and TEF Canada Speaking Section B (convaincre).' }
  }
};
