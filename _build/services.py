# -*- coding: utf-8 -*-
"""Données des six expertises CYL Group Partners.

Chaque expertise possède sa page, son diagnostic interactif et son
formulaire de commande. Les textes restent volontairement sobres :
aucun chiffre, délai ou témoignage inventé.
"""

SERVICES = [
    {
        "slug": "audit-conseil",
        "file": "expertise-audit-conseil.html",
        "num": "01",
        "icon": "audit",
        "name": "Audit & conseil",
        "nav": "Audit & conseil",
        "short": "Un diagnostic honnête et un plan d’action priorisé pour votre établissement.",
        "hero_title": "Voir clair, <em>avant d’agir</em>.",
        "hero_lead": "Un regard extérieur, des constats précis et des priorités réalistes : "
        "nous auditons votre maison pour améliorer ce qui compte vraiment, sans jargon "
        "ni complaisance.",
        "meta_description": "Audit et conseil pour hôtels, restaurants et entreprises à "
        "Ouagadougou : diagnostic terrain, plan d’action priorisé et indicateurs de suivi "
        "avec CYL Group Partners.",
        "image": "gallery-audit",
        "alt": "Visuel CYL Group Partners consacré à l’audit et au conseil",
        "caption": "Un regard expert, sans complaisance",
        "intro_title": "Un audit ne juge pas. <em>Il éclaire.</em>",
        "intro_lead": "Votre établissement a une histoire, des contraintes et des forces. "
        "Notre travail consiste à les comprendre avant de proposer.",
        "intro_text": [
            "Nous observons la maison telle qu’elle fonctionne réellement : les flux, "
            "les gestes, les standards, la relation client, l’organisation des équipes. "
            "Puis nous confrontons ces constats à vos objectifs et à vos moyens.",
            "Le résultat n’est pas un catalogue de recommandations génériques, mais un "
            "plan d’action clair, hiérarchisé et tenable. Vous savez ce qui doit être "
            "fait d’abord, pourquoi, et comment mesurer le progrès.",
        ],
        "offerings": [
            (
                "Nos audits",
                [
                    "Audit général de l’établissement",
                    "Audit culinaire et lecture de la carte",
                    "Hygiène et sécurité alimentaire",
                    "Audit financier et maîtrise des coûts",
                    "Ressources humaines et organisation",
                ],
            ),
            (
                "Ce que vous recevez",
                [
                    "Des constats de terrain documentés",
                    "Un plan d’action priorisé",
                    "Des indicateurs de suivi partagés",
                    "Une restitution claire avec vos équipes",
                    "Un accompagnement pour la mise en œuvre",
                ],
            ),
        ],
        "steps": [
            ("Écouter", "Vos objectifs, vos contraintes et votre vision de la maison, "
             "avant toute grille d’analyse."),
            ("Observer", "Une immersion discrète dans le fonctionnement réel, du premier "
             "accueil au dernier service."),
            ("Mesurer", "Des constats comparés à vos standards, à vos promesses client "
             "et aux bonnes pratiques du métier."),
            ("Prioriser", "Un plan d’action réaliste, classé par impact et par effort, "
             "avec des points de suivi."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Votre établissement est-il prêt à <em>passer un cap</em> ?",
            "intro": "Quatre questions, une lecture immédiate. Ce diagnostic n’est pas un "
            "audit : il vous aide simplement à situer vos priorités.",
            "questions": [
                (
                    "Vos standards de service sont-ils écrits et partagés ?",
                    [
                        ("Pas encore", 0),
                        ("En partie, de façon informelle", 1),
                        ("Oui, et ils sont appliqués au quotidien", 2),
                    ],
                ),
                (
                    "Suivez-vous la satisfaction de vos clients ?",
                    [
                        ("Rarement ou jamais", 0),
                        ("De temps en temps", 1),
                        ("De façon régulière, avec des actions concrètes", 2),
                    ],
                ),
                (
                    "Votre plan d’hygiène et de sécurité est-il à jour ?",
                    [
                        ("Ce n’est pas encore structuré", 0),
                        ("Il existe mais demande à être consolidé", 1),
                        ("Oui, avec des contrôles et des responsables identifiés", 2),
                    ],
                ),
                (
                    "Savez-vous quelles améliorations auraient le plus d’impact ?",
                    [
                        ("Pas vraiment", 0),
                        ("Nous avons quelques intuitions", 1),
                        ("Oui, avec un plan clair et priorisé", 2),
                    ],
                ),
            ],
            "bands": [
                (3, "Les fondations à consolider", "Vos priorités sont encore à clarifier. "
                 "Un audit ciblé permettrait de poser les bases sans disperser vos efforts."),
                (6, "Une base solide, des priorités à préciser", "Votre maison tient debout. "
                 "Il reste à choisir les deux ou trois chantiers qui changeront vraiment "
                 "l’expérience client."),
                (8, "Prêt pour un audit de performance", "Vos fondamentaux sont en place. "
                 "Un regard extérieur peut désormais viser plus haut : cohérence, "
                 "rentabilité et excellence de service."),
            ],
        },
        "form": {
            "title": "Commander cet audit",
            "intro": "Décrivez votre établissement et votre échéance. Nous vous proposons "
            "un périmètre d’audit clair, sans engagement.",
            "extras": [
                {"name": "etablissement", "label": "Établissement", "type": "text",
                 "placeholder": "Nom de votre hôtel, restaurant ou entreprise", "required": True},
                {"name": "activite", "label": "Activité", "type": "select",
                 "options": ["Hôtel", "Restaurant", "Maquis ou bar", "Traiteur",
                             "Entreprise", "Autre"], "required": True},
                {"name": "echeance", "label": "Échéance souhaitée", "type": "select",
                 "options": ["Dès que possible", "Ce mois-ci", "Ce trimestre",
                             "À planifier ensemble"]},
            ],
        },
        "faq": [
            ("Combien de temps dure un audit ?",
             "Le format dépend du périmètre et de la taille de l’établissement. Nous "
             "commençons par un échange de cadrage, puis nous proposons un calendrier "
             "réaliste avant toute intervention."),
            ("L’audit est-il confidentiel ?",
             "Oui. Les constats, les documents et les échanges restent strictement "
             "confidentiels. Nous travaillons avec discrétion, y compris auprès des équipes."),
            ("Intervenez-vous en dehors de Ouagadougou ?",
             "Notre ancrage est à Ouagadougou. Selon la nature du projet, nous étudions "
             "les interventions dans d’autres villes du Burkina Faso et de la sous-région."),
            ("Que se passe-t-il après l’audit ?",
             "Vous repartez avec un plan d’action lisible. Si vous le souhaitez, nous "
             "accompagnons ensuite la mise en œuvre, la formation des équipes ou le "
             "recrutement des profils nécessaires."),
        ],
        "related": ["recrutement-placement", "formation", "restauration-qualite"],
    },
    {
        "slug": "recrutement-placement",
        "file": "expertise-recrutement-placement.html",
        "num": "02",
        "icon": "recruit",
        "name": "Recrutement & placement",
        "nav": "Recrutement & placement",
        "short": "Des profils qualifiés, évalués avec soin et accompagnés à l’intégration.",
        "hero_title": "Les bonnes personnes, <em>au bon endroit</em>.",
        "hero_lead": "Cuisine, salle, hébergement ou encadrement : nous identifions des "
        "professionnels capables de tenir la promesse de votre maison, dès le premier service.",
        "meta_description": "Recrutement et placement hôtelier à Ouagadougou : chefs, "
        "personnel de salle, gouvernantes et encadrement, évalués par CYL Group Partners.",
        "image": "gallery-recruitment",
        "alt": "Visuel CYL Group Partners consacré au recrutement hôtelier",
        "caption": "Les bonnes personnes, au bon endroit",
        "intro_title": "Recruter n’est pas remplir un poste. <em>C’est renforcer une équipe.</em>",
        "intro_lead": "Un bon profil ne se résume pas à un CV. Il tient une posture, un "
        "rythme, une manière de servir et de travailler avec les autres.",
        "intro_text": [
            "Nous partons de votre besoin réel : le poste, le service, les horaires, "
            "l’équipe, le niveau d’exigence. Une fiche de poste claire vaut mieux qu’une "
            "longue annonce.",
            "Nous sourçons, rencontrons et évaluons les candidats avec des mises en "
            "situation professionnelles. Vous recevez une présentation honnête des forces "
            "et des points d’attention, puis nous accompagnons l’intégration.",
        ],
        "offerings": [
            (
                "Métiers couverts",
                [
                    "Cuisine : chefs, seconds, commis",
                    "Salle : maîtres d’hôtel, chefs de rang, serveurs",
                    "Hébergement : gouvernantes, réception, étages",
                    "Encadrement et management d’équipe",
                    "Personnel d’appui et extra",
                ],
            ),
            (
                "Notre méthode",
                [
                    "Définition précise du besoin",
                    "Sourcing et présélection",
                    "Évaluation professionnelle",
                    "Présentation des meilleurs profils",
                    "Accompagnement à l’intégration",
                ],
            ),
        ],
        "steps": [
            ("Cadrer", "Le poste, les compétences attendues, le contexte et les critères "
             "qui feront la différence."),
            ("Chercher", "Un sourcing actif, auprès de professionnels en poste ou en "
             "recherche, dans les métiers concernés."),
            ("Évaluer", "Entretiens, mises en situation et vérification des références "
             "professionnelles."),
            ("Intégrer", "Une présentation transparente, puis un suivi des premières "
             "semaines pour sécuriser la prise de poste."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Votre prochain recrutement est-il <em>bien préparé</em> ?",
            "intro": "Quatre questions pour repérer les points qui font souvent échouer "
            "un bon recrutement — avant même le premier entretien.",
            "questions": [
                (
                    "La fiche de poste est-elle claire et à jour ?",
                    [
                        ("Elle reste à écrire", 0),
                        ("Elle existe mais doit être précisée", 1),
                        ("Oui, avec les compétences et les responsabilités attendues", 2),
                    ],
                ),
                (
                    "Savez-vous quels critères sont réellement décisifs ?",
                    [
                        ("Nous verrons bien à l’entretien", 0),
                        ("Nous avons une idée générale", 1),
                        ("Oui, des critères précis et partagés", 2),
                    ],
                ),
                (
                    "Le délai de recrutement est-il anticipé ?",
                    [
                        ("Nous recrutons dans l’urgence", 0),
                        ("Le besoin est connu mais le calendrier est flou", 1),
                        ("Oui, avec un calendrier et un plan de continuité", 2),
                    ],
                ),
                (
                    "L’intégration du nouveau collaborateur est-elle prévue ?",
                    [
                        ("Chacun se débrouille", 0),
                        ("Un accompagnement informel existe", 1),
                        ("Oui, avec un parcours et des points de suivi", 2),
                    ],
                ),
            ],
            "bands": [
                (3, "Un recrutement à sécuriser", "Le besoin existe, mais les fondations "
                 "manquent encore. Clarifier le poste et les critères évitera bien des "
                 "erreurs de casting."),
                (6, "Un cadre à consolider", "Vous savez ce que vous cherchez. Il reste à "
                 "structurer l’évaluation et l’intégration pour donner toutes ses chances "
                 "au bon profil."),
                (8, "Prêt à rencontrer les bons profils", "Votre cadre est clair. Nous "
                 "pouvons concentrer le travail sur le sourcing et l’évaluation des "
                 "compétences qui comptent."),
            ],
        },
        "form": {
            "title": "Commander un recrutement",
            "intro": "Indiquez le poste et le profil recherché. Nous revenons vers vous "
            "pour préciser le besoin et les étapes.",
            "extras": [
                {"name": "poste", "label": "Poste recherché", "type": "text",
                 "placeholder": "Ex. chef de partie, maître d’hôtel, gouvernante", "required": True},
                {"name": "profils", "label": "Nombre de profils", "type": "select",
                 "options": ["1 profil", "2 à 3 profils", "4 à 6 profils", "Une équipe complète"]},
                {"name": "echeance", "label": "Prise de poste souhaitée", "type": "select",
                 "options": ["Dès que possible", "Sous quelques semaines", "Ce trimestre",
                             "À planifier ensemble"]},
            ],
        },
        "faq": [
            ("Quels métiers couvrez-vous ?",
             "Principalement les métiers de l’hôtellerie, de la restauration et de "
             "l’événementiel : cuisine, salle, hébergement, encadrement et personnel d’appui."),
            ("Que se passe-t-il si le profil ne convient pas ?",
             "Nous poursuivons la recherche et vous proposons d’autres candidats. Notre "
             "objectif est une intégration durable, pas une placement rapide."),
            ("Les échanges sont-ils confidentiels ?",
             "Oui. Les candidats comme les établissements sont informés du cadre, et les "
             "informations partagées restent strictement confidentielles."),
            ("Pouvez-vous recruter hors de Ouagadougou ?",
             "Selon les métiers et le projet, nous étudions des candidatures dans d’autres "
             "villes du Burkina Faso et de la sous-région."),
        ],
        "related": ["formation", "audit-conseil", "evenementiel"],
    },
    {
        "slug": "formation",
        "file": "formation.html",
        "num": "03",
        "icon": "training",
        "name": "Formation",
        "nav": "Formation",
        "short": "Des équipes qui comprennent, progressent et transmettent à leur tour.",
        "hero_title": "Former celles et ceux qui <em>font la différence</em>.",
        "hero_lead": "Le savoir-faire s’apprend. Le savoir-être se cultive. Nous formons "
        "les équipes qui incarnent votre promesse, au quotidien.",
        "meta_description": "Formations en savoir-vivre, service, art de la table, hygiène "
        "et management pour les équipes hôtelières et les entreprises, à Ouagadougou.",
        "image": "formation",
        "alt": "Formation en hôtellerie et événementiel CYL Group Partners",
        "caption": "L’excellence s’apprend",
        "intro_title": "Un geste juste vaut <em>mille consignes</em>.",
        "intro_lead": "Une équipe formée ne se contente pas d’appliquer : elle comprend "
        "pourquoi elle agit, et transmet à son tour.",
        "intro_text": [
            "Nos formations partent du réel : vos espaces, vos cartes, vos clients, vos "
            "pics d’activité. Nous privilégions la mise en situation, les retours précis "
            "et les réflexes utiles dès le lendemain.",
            "Le tout dans une atmosphère exigeante et bienveillante, parce qu’on apprend "
            "mieux quand on se sent respecté. Chaque parcours est adapté à votre maison, "
            "jamais dupliqué tel quel.",
        ],
        "offerings": [
            (
                "Parcours phares",
                [
                    "Savoir-vivre et bonnes manières",
                    "Service et art de la table",
                    "Accueil et relation client",
                    "Hygiène et sécurité alimentaire",
                    "Management de proximité",
                ],
            ),
            (
                "Formats",
                [
                    "Ateliers en établissement",
                    "Sessions intra-entreprise",
                    "Modules intégrés au team building",
                    "Coaching individuel",
                    "Supports et évaluation",
                ],
            ),
        ],
        "steps": [
            ("Observer", "Vos espaces, vos flux, vos gestes et vos moments de vérité."),
            ("Adapter", "Un contenu et un rythme calibrés pour vos équipes et votre niveau "
             "d’exigence."),
            ("Pratiquer", "Mises en situation, jeux de rôle et exercices sur le terrain."),
            ("Ancrer", "Des repères simples, des retours et un suivi pour que les acquis "
             "tiennent dans le temps."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Votre équipe est-elle prête à <em>monter en niveau</em> ?",
            "intro": "Quatre questions pour identifier le bon point de départ. Aucune "
            "réponse n’est un mauvais signe : elle indique simplement une priorité.",
            "questions": [
                (
                    "Les gestes de service sont-ils partagés par toute l’équipe ?",
                    [
                        ("Chacun fait à sa manière", 0),
                        ("Ils sont connus mais inégalement appliqués", 1),
                        ("Oui, avec des repères clairs et réguliers", 2),
                    ],
                ),
                (
                    "Les collaborateurs reçoivent-ils des retours constructifs ?",
                    [
                        ("Rarement", 0),
                        ("De temps en temps", 1),
                        ("Oui, dans un cadre régulier", 2),
                    ],
                ),
                (
                    "L’accueil et la relation client sont-ils traités comme une compétence ?",
                    [
                        ("On compte sur le naturel", 0),
                        ("Quelques principes sont rappelés", 1),
                        ("Oui, ils sont formés et évalués", 2),
                    ],
                ),
                (
                    "Savez-vous quel programme aurait le plus d’impact aujourd’hui ?",
                    [
                        ("Pas encore", 0),
                        ("Nous hésitons entre plusieurs besoins", 1),
                        ("Oui, une priorité claire est identifiée", 2),
                    ],
                ),
            ],
            "bands": [
                (3, "Commencer par les fondamentaux", "Les bases de l’accueil et du service "
                 "sont encore à poser. Un parcours court et concret donnera rapidement des "
                 "résultats visibles."),
                (6, "Structurer et harmoniser", "Les réflexes existent. Il s’agit maintenant "
                 "de les rendre cohérents, partagés et durables au sein de l’équipe."),
                (8, "Viser l’excellence", "Votre équipe a déjà des repères solides. Un "
                 "programme avancé peut travailler la finesse, le leadership et la "
                 "transmission."),
            ],
        },
        "form": {
            "title": "Commander une formation",
            "intro": "Précisez le thème, le nombre de participants et le format envisagé. "
            "Nous construisons ensuite un programme sur mesure.",
            "extras": [
                {"name": "participants", "label": "Participants", "type": "select",
                 "options": ["Moins de 10", "10 à 20", "20 à 40", "Plus de 40"]},
                {"name": "theme", "label": "Thème prioritaire", "type": "select",
                 "options": ["Savoir-vivre & élégance", "Service & art de la table",
                             "Accueil & relation client", "Hygiène & sécurité alimentaire",
                             "Management & leadership", "Plusieurs thèmes"]},
                {"name": "format", "label": "Format souhaité", "type": "select",
                 "options": ["Dans notre établissement", "Dans un lieu partenaire",
                             "À distance", "À définir ensemble"]},
            ],
        },
        "faq": [
            ("Où se déroulent les formations ?",
             "Dans votre établissement, dans un lieu partenaire ou sur le terrain d’un "
             "événement. Nous privilégions le contexte réel pour que les acquis deviennent "
             "immédiatement utiles."),
            ("Combien de participants par session ?",
             "Nous recommandons des groupes de taille raisonnable pour favoriser la pratique "
             "et l’attention individuelle. Le format exact est défini avec vous."),
            ("Les formations peuvent-elles s’intégrer à un team building ?",
             "Oui. Le savoir-vivre et l’art de la table peuvent être intégrés à un programme "
             "de cohésion, avec des ateliers pratiques et un moment convivial."),
            ("Comment mesurez-vous les progrès ?",
             "Par l’observation, les mises en situation et les retours des équipes. Nous "
             "partageons avec vous des points d’étape et des ajustements concrets."),
        ],
        "related": ["audit-conseil", "recrutement-placement", "evenementiel"],
    },
    {
        "slug": "evenementiel",
        "file": "evenements.html",
        "num": "04",
        "icon": "events",
        "name": "Événementiel",
        "nav": "Événementiel",
        "short": "Mariages, team building et réceptions orchestrés avec justesse.",
        "hero_title": "Des événements <em>à la hauteur</em> de vos promesses.",
        "hero_lead": "Mariages, team building, séminaires et réceptions : nous orchestrons "
        "l’expérience autant que le programme.",
        "meta_description": "Mariages, team building, séminaires et réceptions à "
        "Ouagadougou : CYL Group Partners conçoit et orchestre des événements élégants, "
        "fluides et mémorables.",
        "image": "mariage",
        "alt": "Mariage élégant avec CYL Group Partners",
        "caption": "L’émotion se prépare",
        "intro_title": "L’élégance n’est jamais <em>un hasard</em>.",
        "intro_lead": "Un événement réussi se mesure à ce que l’on ressent : la fluidité, "
        "la lumière, le service qui arrive au bon moment sans se faire remarquer.",
        "intro_text": [
            "Nous concevons chaque projet comme une maison éphémère : une intention claire, "
            "des prestataires choisis avec soin, des équipes briefées et un œil sur chaque "
            "détail.",
            "Notre rôle est de rendre l’exceptionnel naturel — pour vous comme pour vos "
            "invités. Vous profitez, nous veillons.",
        ],
        "offerings": [
            (
                "Occasions",
                [
                    "Mariages et cérémonies",
                    "Team building et séminaires",
                    "Cocktails et dîners de gala",
                    "Réceptions privées",
                    "Événements de marque",
                ],
            ),
            (
                "Notre prise en charge",
                [
                    "Conception et direction artistique",
                    "Sélection des lieux et prestataires",
                    "Coordination du jour J",
                    "Service et protocole",
                    "Gestion des invités et du timing",
                ],
            ),
        ],
        "steps": [
            ("Comprendre", "Votre intention, vos invités, votre budget et vos contraintes : "
             "les bonnes questions avant de dessiner."),
            ("Concevoir", "Scénographie, déroulé, prestataires et protocole, dans une "
             "proposition claire et fidèle à votre image."),
            ("Orchestrer", "Briefs précis, répétitions et coordination sur place pour un "
             "jour J sans improvisation."),
            ("Veiller", "Jusqu’au dernier invité, une attention constante aux détails qui "
             "font la différence."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Quel événement <em>vous ressemble</em> ?",
            "intro": "Quatre questions pour esquisser le format le plus juste. Le résultat "
            "est une piste, pas une recette : nous l’affinerons ensemble.",
            "questions": [
                (
                    "Quelle est l’occasion ?",
                    [
                        ("Une réception privée ou familiale", 0),
                        ("Un événement d’entreprise", 1),
                        ("Un mariage", 2),
                        ("Une célébration d’envergure", 3),
                    ],
                ),
                (
                    "Combien d’invités imaginez-vous ?",
                    [
                        ("Moins de 50", 0),
                        ("50 à 150", 1),
                        ("150 à 400", 2),
                        ("Plus de 400", 3),
                    ],
                ),
                (
                    "Quelle atmosphère recherchez-vous ?",
                    [
                        ("Intime et chaleureuse", 0),
                        ("Élégante et sobre", 1),
                        ("Festive et généreuse", 2),
                        ("Spectaculaire et mémorable", 3),
                    ],
                ),
                (
                    "Quelle est votre priorité ?",
                    [
                        ("Maîtriser le budget", 0),
                        ("Soigner l’expérience des invités", 1),
                        ("Fédérer une équipe", 2),
                        ("Marquer les esprits", 3),
                    ],
                ),
            ],
            "bands": [
                (3, "Une réception sur mesure", "Un format intime, où la justesse des "
                 "détails et la qualité du service comptent plus que le volume."),
                (6, "Une célébration élégante", "Un événement à taille humaine, avec une "
                 "scénographie soignée et un déroulé fluide."),
                (9, "Une expérience fédératrice", "Un format qui rassemble, qu’il s’agisse "
                 "d’un team building, d’un séminaire ou d’une grande réception."),
                (12, "Une signature CYL", "Un événement d’envergure, pensé comme une "
                 "expérience complète : lieu, scénographie, service et émotion."),
            ],
        },
        "form": {
            "title": "Commander votre événement",
            "intro": "Une date, une envie, une contrainte : dites-nous tout. Nous revenons "
            "vers vous avec une première intention et les prochaines étapes.",
            "extras": [
                {"name": "type", "label": "Type d’événement", "type": "select",
                 "options": ["Mariage", "Team building", "Séminaire ou conférence",
                             "Cocktail ou dîner de gala", "Réception privée",
                             "Événement de marque"], "required": True},
                {"name": "date", "label": "Date souhaitée", "type": "date"},
                {"name": "invites", "label": "Nombre d’invités", "type": "number",
                 "placeholder": "Ex. 120", "min": "1"},
                {"name": "lieu", "label": "Lieu envisagé", "type": "text",
                 "placeholder": "Ouagadougou, Loumbila, autre…"},
            ],
        },
        "faq": [
            ("Combien de temps à l’avance faut-il vous contacter ?",
             "Le plus tôt possible, surtout pour un mariage ou un grand événement. Un délai "
             "confortable permet de choisir le lieu, les prestataires et de répéter sereinement."),
            ("Travaillez-vous avec les particuliers ?",
             "Oui, notamment pour les mariages, réceptions privées et cérémonies. Nous "
             "adaptons le dispositif à chaque projet et à chaque budget."),
            ("Pouvez-vous gérer le service et le protocole ?",
             "Oui. Nous pouvons prendre en charge la coordination, le service, le protocole "
             "et la gestion du timing, en lien avec vos autres prestataires."),
            ("Intervenez-vous en dehors de Ouagadougou ?",
             "Oui, selon le projet et le lieu. Nous étudions les événements à Loumbila et "
             "dans d’autres villes du Burkina Faso."),
        ],
        "related": ["formation", "voyages-tourisme", "recrutement-placement"],
    },
    {
        "slug": "voyages-tourisme",
        "file": "expertise-voyages-tourisme.html",
        "num": "05",
        "icon": "travel",
        "name": "Voyages & tourisme",
        "nav": "Voyages & tourisme",
        "short": "Des séjours et déplacements pensés avec le même soin qu’une réception.",
        "hero_title": "Voir plus loin, <em>sans rien laisser au hasard</em>.",
        "hero_lead": "Séjours, découvertes et déplacements professionnels : nous "
        "organisons des expériences fluides, confortables et soignées, du premier "
        "message au retour.",
        "meta_description": "Voyages et tourisme à Ouagadougou : séjours, voyages de "
        "groupe, déplacements professionnels et découvertes culturelles organisés par "
        "CYL Group Partners.",
        "image": "gallery-direction",
        "alt": "Visuel CYL Group Partners consacré aux voyages et au tourisme",
        "caption": "L’hospitalité voyage avec vous",
        "intro_title": "Le luxe, c’est de <em>ne penser à rien</em>.",
        "intro_lead": "Un voyage réussi commence bien avant le départ : un itinéraire "
        "clair, des partenaires fiables et une assistance qui ne disparaît pas en route.",
        "intro_text": [
            "Nous concevons des séjours et des déplacements autour de vos envies, de votre "
            "rythme et de vos contraintes. Affaires, découverte, groupe ou escapade : "
            "chaque programme a sa propre logique.",
            "Notre différence tient au soin : des étapes réalistes, des temps de respiration, "
            "des adresses choisies et un interlocuteur unique qui suit le projet de bout "
            "en bout.",
        ],
        "offerings": [
            (
                "Nos prestations",
                [
                    "Séjours et escapades",
                    "Voyages de groupe",
                    "Déplacements professionnels",
                    "Découvertes culturelles",
                    "Organisation de bout en bout",
                ],
            ),
            (
                "Notre attention",
                [
                    "Itinéraires sur mesure",
                    "Sélection des partenaires",
                    "Confort et tranquillité",
                    "Assistance pendant le séjour",
                    "Un interlocuteur unique",
                ],
            ),
        ],
        "steps": [
            ("Écouter", "Vos envies, votre budget, votre rythme et les contraintes du "
             "groupe."),
            ("Dessiner", "Un itinéraire lisible, avec des étapes réalistes et des temps "
             "libres."),
            ("Réserver", "Des partenaires sélectionnés et des confirmations suivies une "
             "par une."),
            ("Accompagner", "Une assistance pendant le séjour et un bilan au retour."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Quel voyage <em>vous ressemble</em> ?",
            "intro": "Quatre questions pour identifier le format le plus probable. Nous "
            "le préciserons ensuite avec vous, destination par destination.",
            "questions": [
                (
                    "Vous partez…",
                    [
                        ("En couple ou en famille", 0),
                        ("Entre amis", 1),
                        ("En groupe organisé", 2),
                        ("Pour le travail", 3),
                    ],
                ),
                (
                    "Combien de temps souhaitez-vous partir ?",
                    [
                        ("Un week-end", 0),
                        ("Quelques jours", 1),
                        ("Une semaine ou plus", 2),
                        ("Selon les besoins du projet", 3),
                    ],
                ),
                (
                    "Qu’attendez-vous en priorité ?",
                    [
                        ("Du repos", 0),
                        ("De la découverte", 1),
                        ("De la cohésion de groupe", 2),
                        ("De l’efficacité", 3),
                    ],
                ),
                (
                    "Quel niveau de confort recherchez-vous ?",
                    [
                        ("Simple et confortable", 0),
                        ("Soigné", 1),
                        ("Haut de gamme", 2),
                        ("Un accompagnement complet", 3),
                    ],
                ),
            ],
            "bands": [
                (3, "Une escapade ressourçante", "Un format court, confortable et sans "
                 "surprise, pour souffler vraiment."),
                (6, "Un séjour de découverte", "Un itinéraire équilibré entre découvertes, "
                 "temps libres et adresses choisies."),
                (9, "Un voyage de groupe", "Un programme fédérateur, pensé pour que chacun "
                 "trouve sa place et que le groupe avance ensemble."),
                (12, "Un déplacement sur mesure", "Une organisation précise et discrète, "
                 "pensée pour les contraintes professionnelles et les agendas chargés."),
            ],
        },
        "form": {
            "title": "Commander votre voyage",
            "intro": "Parlez-nous de la destination, de la période et du nombre de "
            "voyageurs. Nous vous proposons ensuite un itinéraire.",
            "extras": [
                {"name": "destination", "label": "Destination souhaitée", "type": "text",
                 "placeholder": "Pays, ville ou région", "required": True},
                {"name": "periode", "label": "Période envisagée", "type": "text",
                 "placeholder": "Ex. mars 2027, vacances de fin d’année…"},
                {"name": "voyageurs", "label": "Nombre de voyageurs", "type": "number",
                 "placeholder": "Ex. 8", "min": "1"},
            ],
        },
        "faq": [
            ("Organisez-vous les voyages hors du Burkina Faso ?",
             "Oui, selon la destination et le projet. Nous étudions chaque demande avec "
             "les partenaires locaux nécessaires."),
            ("Pouvez-vous gérer un groupe important ?",
             "Oui, dans la limite des disponibilités et des destinations. Le format est "
             "défini avec vous en fonction du nombre de voyageurs et du programme."),
            ("Les voyages d’affaires sont-ils pris en charge ?",
             "Oui : déplacements, hébergement, transferts et organisation sur place. "
             "L’objectif est de vous libérer l’esprit pour vos rendez-vous."),
            ("Comment se passe la réservation ?",
             "Nous validons ensemble l’itinéraire et le budget, puis nous lançons les "
             "réservations et vous transmettons un programme clair."),
        ],
        "related": ["evenementiel", "formation", "audit-conseil"],
    },
    {
        "slug": "restauration-qualite",
        "file": "expertise-restauration-qualite.html",
        "num": "06",
        "icon": "food",
        "name": "Restauration & qualité",
        "nav": "Restauration & qualité",
        "short": "Distribution, traçabilité et hygiène : le goût juste, en toute confiance.",
        "hero_title": "Le goût juste, <em>et la confiance</em>.",
        "hero_lead": "Distribution, qualité agroalimentaire, traçabilité : nous aidons "
        "les maisons qui veulent protéger leur réputation et la santé de leurs clients, "
        "à chaque étape de la chaîne.",
        "meta_description": "Restauration et qualité agroalimentaire à Ouagadougou : "
        "distribution, traçabilité, hygiène et amélioration continue avec CYL Group Partners.",
        "image": "gallery-quality",
        "alt": "Visuel CYL Group Partners consacré à la qualité agroalimentaire",
        "caption": "La qualité, bien au-delà du goût",
        "intro_title": "Une bonne cuisine commence par <em>de bons réflexes</em>.",
        "intro_lead": "La qualité n’est pas un contrôle ponctuel. C’est une chaîne de "
        "décisions, du fournisseur à l’assiette, du stockage au service.",
        "intro_text": [
            "Nous accompagnons les restaurants, hôtels, traiteurs et distributeurs dans "
            "leur organisation qualité : approvisionnement, traçabilité, hygiène, "
            "étiquetage et maîtrise des risques.",
            "Notre approche reste pragmatique : des procédures compréhensibles, des "
            "responsables identifiés et des contrôles utiles. La qualité ne doit pas "
            "alourdir le service, elle doit le protéger.",
        ],
        "offerings": [
            (
                "Nos interventions",
                [
                    "Distribution et approvisionnement",
                    "Qualité agroalimentaire",
                    "Traçabilité et étiquetage",
                    "Hygiène et sécurité",
                    "Amélioration continue",
                ],
            ),
            (
                "Les piliers de la qualité",
                [
                    "Bon goût et sécurité sanitaire",
                    "Qualité commerciale",
                    "Maîtrise des risques",
                    "Formation des équipes",
                    "Contrôle et suivi",
                ],
            ),
        ],
        "steps": [
            ("Cartographier", "Les flux, les produits, les fournisseurs et les points "
             "critiques de votre chaîne."),
            ("Structurer", "Des procédures simples, des responsabilités claires et des "
             "traçabilités tenables."),
            ("Former", "Les gestes justes et les réflexes de contrôle, au plus près du "
             "travail réel."),
            ("Suivre", "Des indicateurs, des audits internes et des ajustements dans la "
             "durée."),
        ],
        "survey": {
            "eyebrow": "Diagnostic express",
            "title": "Où en est votre <em>maîtrise qualité</em> ?",
            "intro": "Quatre questions pour situer votre organisation. Le résultat vous "
            "donne une première lecture, à confirmer sur le terrain.",
            "questions": [
                (
                    "Pouvez-vous retrouver l’origine d’un produit servi ?",
                    [
                        ("Difficilement", 0),
                        ("Pour certains produits seulement", 1),
                        ("Oui, pour l’essentiel de la carte", 2),
                    ],
                ),
                (
                    "Les contrôles d’hygiène sont-ils planifiés et tracés ?",
                    [
                        ("Ils sont informels", 0),
                        ("Ils existent mais sans traçabilité complète", 1),
                        ("Oui, avec un plan et des relevés", 2),
                    ],
                ),
                (
                    "Vos fournisseurs sont-ils évalués régulièrement ?",
                    [
                        ("Nous travaillons au fil des besoins", 0),
                        ("Quelques critères existent", 1),
                        ("Oui, avec une évaluation suivie", 2),
                    ],
                ),
                (
                    "Les équipes sont-elles formées aux bonnes pratiques ?",
                    [
                        ("Sur le tas", 0),
                        ("Une partie seulement", 1),
                        ("Oui, avec des rappels réguliers", 2),
                    ],
                ),
            ],
            "bands": [
                (3, "Les bases à sécuriser", "Votre organisation qualité reste à structurer. "
                 "Un plan simple et progressif permettrait de réduire les risques rapidement."),
                (6, "Une qualité à consolider", "Les réflexes existent, mais la traçabilité "
                 "et le suivi peuvent être renforcés pour tenir dans la durée."),
                (8, "Une maîtrise solide", "Votre organisation est en place. L’enjeu devient "
                 "l’amélioration continue et la transmission des bonnes pratiques."),
            ],
        },
        "form": {
            "title": "Commander un accompagnement qualité",
            "intro": "Précisez votre activité et votre priorité. Nous vous proposons un "
            "diagnostic et un plan d’action adaptés.",
            "extras": [
                {"name": "activite", "label": "Activité", "type": "select",
                 "options": ["Restaurant", "Hôtel", "Traiteur", "Distribution",
                             "Production agroalimentaire", "Autre"], "required": True},
                {"name": "volume", "label": "Volume ou fréquence", "type": "text",
                 "placeholder": "Ex. 200 couverts par jour, 3 livraisons par semaine…"},
                {"name": "priorite", "label": "Priorité", "type": "select",
                 "options": ["Hygiène & sécurité", "Traçabilité", "Approvisionnement",
                             "Formation des équipes", "Audit complet"]},
            ],
        },
        "faq": [
            ("Travaillez-vous avec les petits établissements ?",
             "Oui. Le dispositif est proportionné à votre activité, à vos moyens et à vos "
             "priorités. Une maquis ou un restaurant indépendant peut être accompagné "
             "comme une structure plus grande."),
            ("Proposez-vous des audits d’hygiène ?",
             "Oui, dans le cadre d’un diagnostic qualité plus large ou d’une intervention "
             "ciblée. Nous privilégions les solutions applicables au quotidien."),
            ("Pouvez-vous aider à la traçabilité ?",
             "Oui : identification des produits, suivi des lots, étiquetage et organisation "
             "des enregistrements."),
            ("La qualité peut-elle coexister avec un service rapide ?",
             "Oui, à condition que les procédures soient simples et intégrées au geste de "
             "travail. C’est tout l’enjeu de notre accompagnement."),
        ],
        "related": ["audit-conseil", "formation", "recrutement-placement"],
    },
]

BY_SLUG = {service["slug"]: service for service in SERVICES}


def get(slug):
    return BY_SLUG[slug]
