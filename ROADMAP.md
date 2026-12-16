# ROADMAP — Construction progressive de Looping-

Cette roadmap ordonne les demandes de docs/memory/REQUESTS.json. Elle constitue le plan documentaire courant ; elle n’est ni une queue exécutable ni une activation automatique de tous les lots. L’action globale unique reste dans NEXT_ACTION.md. Les phases du plan préparatoire importé conservent leur provenance ; la présente roadmap est leur déclinaison pour ce dépôt.

| Phase | État actuel | Dépendances | Résultat et livrables | Condition de sortie |
|---|---|---|---|---|
| RP-00 — Sources et chronologie | Corpus accessible enregistré ; lacunes ouvertes | Aucune | U01..U10, sources historiques, ledger et preuves d’import ; REQ-005/009/011 | Sources accessibles vérifiées ; couverture et lacunes explicites ; reconstitution exhaustive non prétendue |
| RP-01 — Mémoire et registre | DOCUMENTED et relu sur GitHub ; preuves dans le checkpoint | RP-00 | Mémoire canonique, 20 demandes, méthode, contexte, architecture initiale, roadmap ; REQ-001/002/006/010/012..020 | Propriétaires uniques, sources exactes, références cohérentes, intake revu et relecture GitHub |
| RP-02 — Baseline et qualification | QUALIFIED_WITH_KNOWN_DEFECTS historique ; CI-B01/B02 corrigés par PR #3 et autorité locale PR #4 | RP-01 | BASELINE, inventaire, qualification, risques/dépendances/critères et reports explicites | Capture/qualification achevée ; CI et gates opérationnels ne sont pas clôturés |
| RP-03 — Constitution documentaire et workflows | W1_DOCUMENTED_W2_READY | RP-02 qualifiée | WORK-SPEC-W1-001 : contrat W1 en premier, squelette, propriétaires, entrées/sorties, cas nouveau/existant | Contrat complet et traçable ; aucune capacité déclarée implémentée |
| RP-04 — Cahier des charges et architecture cible | Initialisation documentaire faite ; détail PLANNED | RP-03 | Besoins, règles métier, données, qualité, profils d’application de BASE, contrats d’intégration ; REQ-008/019 | Informations manquantes et décisions ouvertes visibles ; conception suffisante pour le lot concerné |
| RP-05 — Contrat moteur et premier raccordement | SPECIFIED_NOT_IMPLEMENTED | RP-04 | Schéma/version BASE, chargeur, rattachements, compatibilité du prototype et ports existants ; REQ-007/008 | Scénarios de validation définis, lot borné admis, raccordement démontré avec ses limites |
| RP-06 — Boucle complète démontrée | PLANNED | RP-05 | Une instruction accessible → source → demande → document → plan → travail autorisé → preuve → reprise | Traçabilité bout en bout, ambiguïté/contradiction et interruption traitées ; non-régression démontrée |
| RP-07 — Produit applicatif et exploitation | PLANNED ; aucune infrastructure activée | RP-06 | Interface, API, persistance et déploiement selon besoins et décisions ultérieurs | Autorisations, environnement, tests, preuves de livraison et d’observation réels ; aucune déduction d’état |

## Ordre de travail et retours
La collecte reste ouverte pendant les phases suivantes : une nouvelle source reçoit un intake, puis une qualification et une analyse d’impact. Une contradiction renvoie vers la première décision ou sortie concernée ; elle ne réinitialise pas tout le projet. Un changement de besoin réévalue les dépendances avant de modifier le plan. Les statuts d’une phase ne remplacent pas ceux de chaque demande.

## Livrable à détailler en premier après la baseline
Le mécanisme W1 de constitution et coordination documentaire : connaître le squelette attendu ; comparer les fichiers présents ; distinguer autorités, registres, modèles et adaptateurs ; créer seulement le nécessaire ; inscrire relations et obligations ; vérifier l’intégrité ; laisser une reprise fiable. Les autres workflows sont reliés à ce sous-système après sa définition, sans perdre leurs sources historiques.

## Validation et disponibilité
La présence des documents ne signifie pas readiness du moteur ou du déploiement. Le lot documentaire est contrôlé par parsing JSON, fidélité des sources, intégrité des liens et comparaison du tree Git ; la CI historique comportait des points d’arrêt, corrigés par PR #3. Le checkpoint doit porter les preuves de publication après relecture. Aucune date de livraison ni charge non évaluée n’est inventée.

## Passage de découverte
ADR-0003 distingue la clôture de capture/qualification de WORK-DISCOVER-001 et la CI complète en échec à la date de baseline. RP-03 est accessible à la spécification documentaire ; les gates d’activation et la clôture GREEN restent ouverts.

## Décomposition détaillée du restant — mandat du 16 décembre 2026
Ce tableau complète les phases existantes. Les repères ci-dessous sont des sous-étapes documentaires, pas de nouveaux work-items ni une autorisation de mutation. Une seule prochaine action est routée par NEXT_ACTION et la file native. Les travaux externes ont leurs propres autorités.

| Repère | Travail / résultat attendu | Dépendance | Critère de sortie | État |
|---|---|---|---|---|
| RP-02.A | Réconcilier preuves CI-B01/B02 et autorité locale | PR #3/#4 | preuves exact SHA, historique conservé | preuves obtenues |
| RP-02.B | Observer déclenchements planifiés GACR | RP-02.A | runs schedule réussis et absence de régression observée | à observer |
| RP-02.C | Réconcilier GRT #347 avec main, revue, CI, publication et pilote | chantier externe GR-000346 | livraison GRT attestée ; pas d'écrasement des états | externe, candidat CI vert |
| RP-02.D | Qualifier adoption/mise à niveau Looping et PR #2 de liaison MCP/S1/S2 | RP-02.C pour distribution ; mandat distinct #2 | diff préservant bindings, revue, preuve réelle | à qualifier |
| RP-03.A | W1 contrat, matrice, squelette et deux parcours | WORK-SPEC-W1-001 DONE documentaire | contrat complet | spécification publiée |
| RP-03.B | W1 revue technique, CI, preuve et transition native | RP-03.A | critères W1 et autorité de transition | documentaire terminé ; revue humaine indépendante non attestée |
| RP-03.C | W2 arrivée, audit, réconciliation | W1 validé | contrat/fixtures, séparation des portes | READY |
| RP-03.D | W3 collecte, qualification et intake | W1/W2 | provenance, dédup, contradiction, rattachements | à spécifier |
| RP-03.E | T1 mémoire/continuité et T2 intégrité/traçabilité | W1–W3 | tests de reprise, exact HEAD, absence de doublons | à spécifier |
| RP-04.A | W4 cahier des charges évolutif | RP-03 | besoins, règles métier, profils, inconnues, critères | à détailler |
| RP-04.B | W5 design : données, UX, API, sécurité, architecture | W4 | contrats et ADR qualifiés | à détailler |
| RP-04.C | W6 arbitrage, dépendances, priorités et ressources | W4/W5 | plan et critères de lots admis | à détailler |
| RP-05.A | Schéma/version BASE, chargeur et validation | RP-04 | fidélité aux 55 nœuds/28 relations, tests | à réaliser |
| RP-05.B | Qualification du prototype, ports et raccordement moteur | RP-05.A | intégration additive, tests, rollback | à réaliser |
| RP-05.C | W7 réalisation, W8 vérification, W9 livraison, W10 impact | RP-05.A/B | contrats, tests et preuve de non-régression | à réaliser |
| RP-06.A | Scénario bout en bout instruction → source → demande → document → travail → preuve | RP-05 | exécution autorisée et vérifiable | à démontrer |
| RP-06.B | Reprise après interruption, déduplication et contrôle de collisions | RP-06.A | preuve réelle, aucune perte ni double exécution | à démontrer |
| RP-06.C | Recette de réveil planifié et continuité hors connexion | RP-06.B, accès autorisé | run programmé réel, résultat durable | à démontrer |
| RP-07.A | Produit applicatif, UI/API/persistance | RP-06 | décisions de stack, sécurité, tests et critères | à concevoir |
| RP-07.B | Infrastructure et intégration MCP autorisées | RP-07.A, mandat externe | environnement observé, droits, secrets hors Git | à qualifier |
| RP-07.C | Livraison et exploitation | RP-07.A/B | CI/revue/déploiement et observation attestés | restant |

Les lacunes historiques LOOP-REQ-005/015 restent ouvertes en transversal. Ne pas reporter un blocage externe sur un lot indépendant admissible. Aucun déploiement, nouveau droit, ni fusion externe n'est autorisé par le tableau.

## Liaison à la file native
W1 documentaire est DONE au titre des preuves PR #5 ; W2 est READY. Les 18 autres successeurs sont PENDING (pas dispatchables). La file unique .governance/work/work-items.json contient les identifiants, priorités, dépendances, sorties et critères détaillés. Les étapes externes GRT #347 et Looping #2 restent suivies à leurs autorités respectives ; aucune nouvelle queue. Les transitions READY/DONE exigent preuve, autorité, dépendances, exact HEAD et contrôle des collisions. Les statuts d'exécution ne doivent pas être déduits d'un texte de roadmap.
