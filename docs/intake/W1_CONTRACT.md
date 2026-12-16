# W1 — Contrat de constitution et coordination documentaire

- Référence existante : WORK-SPEC-W1-001 ; RP-03 ; SPECIFY_DOCUMENT_CONSTITUTION_WORKFLOW.
- Version 1.0 ; état SPECIFIED_NOT_IMPLEMENTED ; contrat documentaire publié par PR #5.
- Baseline d'entrée : ab13be4a5691428a654633fc33f5f9c52cf16a8c. Mandat propriétaire du 16 décembre 2026.
- Périmètre : DOCUMENTATION_ONLY. Ni session, claim, reçu F1, permission, ni activation du moteur ne sont produits par ce contrat.
- Sources : PROJECT_CONTEXT.md, docs/WORK_METHOD.md, docs/ARCHITECTURE.md, docs/intake/BASE_REGISTRY.json, docs/intake/WORKFLOW_MAPPING.md, docs/memory/REQUESTS.json, ADR-0002/0003, NEXT_ACTION.md.
- Exigences : LOOP-REQ-003/004/007/008/014/015/016/017/018/019/020. W1 ne clôt pas les exigences W2–W10 ni les lacunes historiques.

## 1. Entrées et préconditions
Identité du dépôt, profil observé, branche canonique, HEAD exact, source et empreinte, mission, route d'entrée attestée, permissions natives et domaine de collision ; inventaire du tree Git, propriétaires, sources, demandes, décisions, travaux et checkpoints ; référence BASE sans activation implicite de ses technologies. Le mode d'entrée A ou B conserve son autorité propre. En mode A, claim et contrôles natifs obligatoires ; en mode B, sélection explicite, identité GitHub, autorisation locale et permissions effectives. Aucune valeur manquante n'est inventée. L'absence de preuve bloque uniquement les opérations dépendantes.

## 2. Matrice de propriété et squelette
| Classe | Propriétaire existant / cible | Entrée | Sortie / règle |
|---|---|---|---|
| Obligatoire | 00_START_HERE.md, GOVERNANCE.md, SOURCE_OF_TRUTH.md | identité et politique | route, hiérarchie ; ne pas écraser |
| Obligatoire | PROJECT_CONTEXT.md | besoins, périmètre, sources | contexte qualifié |
| Obligatoire | STATUS.md | preuves CI/runtime | état actuel, limites |
| Obligatoire | docs/intake/SOURCE_REGISTER.json, sources | documents accessibles | provenance et empreintes ; archives conservées |
| Obligatoire | docs/intake/BASE_REGISTRY.json | huit familles U06 | référence dérivée, 55 nœuds historiques |
| Obligatoire | docs/memory/CONVERSATION_LEDGER.json | échanges accessibles | index avec lacunes, dates inconnues null |
| Obligatoire | docs/memory/REQUESTS.json | besoins qualifiés | demandes, dépendances, critères ; pas de queue |
| Obligatoire | docs/WORK_METHOD.md, docs/intake/WORKFLOW_MAPPING.md | principes et contrats | méthode et catalogue |
| Obligatoire | docs/ARCHITECTURE.md, docs/DECISIONS.md, ADR | exigences et arbitrages | architecture et décisions distinctes |
| Obligatoire | ROADMAP.md, TODO.md | demandes et dépendances | plan détaillé et restant ; projection documentaire |
| Obligatoire | .governance/work/work-items.json, claims.json | admission native | seule file exécutable et claims |
| Obligatoire | .governance/canonical-memory/current.json, docs/memory/CHECKPOINT.json, NEXT_ACTION.md | résultats vérifiés | pointeur, preuve et reprise unique |
| Obligatoire | docs/memory/ACTIONS.json, SUIVI.md, WORK_LOG.md | actions effectivement observées | journal et historique, références croisées |
| Conditionnel | .governance/project-profile.json, infrastructure-intent.json, mcp-binding.json, access-plan.json | observation propre au projet | états/intentions distincts ; préserver les bindings |
| Conditionnel | docs/baseline/, preuves, tests, contrats API/données | inventaire et besoins concrets | qualification et validation ; pas de faux runtime |
| Modèle | manifeste et scripts de création/adoption/mise à niveau GRT | source versionnée | distribution statique seulement, aucun état central |
| Adaptateur | intake natif, GACR, GitHub CI, port MCP éventuel | autorité propre et contrat | action/résultat observable, aucune permission dérivée |

Un document manquant est d'abord identifié et proposé ; il ne devient obligatoire qu'en vertu de son propriétaire ou d'une décision acceptée. Ne jamais recréer une autorité équivalente sous un autre chemin.

## 3. Algorithme fonctionnel
| Étape | Entrée | Traitement | Sortie | Critère |
|---|---|---|---|---|
| W1.01 | dépôt, mandat | authentifier, observer HEAD/PR/claims | contexte exact | preuve native |
| W1.02 | tree, sources | inventorier et classifier | inventaire différentiel | chaque chemin observé |
| W1.03 | inventaire, BASE | associer propriétaire, type et référence | matrice applicable | aucun doublon canonique |
| W1.04 | écarts | qualifier EXISTING/INCOMPLETE/MISSING/CONFLICT/NOT_APPLICABLE/UNOBSERVED | propositions | conflit en HOLD, inconnu explicite |
| W1.05 | propositions | sélectionner ajout, lien, correction ciblée ou aucune action | plan et dépendances | aucun écrasement |
| W1.06 | plan admissible | préparer modifications atomiques bornées | candidat Git | HEAD/autorité revalidés |
| W1.07 | candidat | parser, résoudre références, vérifier IDs, dépendances, empreintes, non-régression | preuves | tests applicables, aucune suppression non admise |
| W1.08 | résultats | CI exact SHA, revue requise, publication et relecture | preuve Git | candidat distinct de main |
| W1.09 | preuve | actualiser propriétaires, checkpoint et prochaine action | reprise | pas de second work-item pour même tâche |

Projet nouveau : observer les fichiers réellement initialisés par GRT, appliquer le manifeste portable et les modèles autorisés, initialiser les seuls propriétaires absents ; vérifier la séparation source/client, la politique locale, les valeurs inconnues et l'idempotence.
Projet existant : partir du tree et des autorités réelles, conserver fichiers personnalisés, claims, historique, bindings, versions et contenus ; ajouter uniquement les manques validés, traiter les divergences au propriétaire compétent. Une seconde exécution sans delta ne produit pas de commit. Aucun retour automatique à un template ancien.

## 4. Coordination, erreurs et reprise
Une source -> une ou plusieurs demandes -> décision/document -> phase -> travail admis -> preuve -> état/checkpoint. Les liens de provenance, composition, dépendance et impact restent distincts. Un nouvel intake n'accorde aucun droit ni claim.
HEAD_MOVED : arrêter l'écriture, réobserver, réconcilier ; AUTHORITY_UNAVAILABLE : lecture seulement ; COLLISION : différer le domaine occupé ; CONFLICT : HOLD_FOR_REVIEW avec références opposées ; MISSING_SOURCE : question ouverte ; CI_FAILURE : reproduire et corriger sur même PR, ne pas désactiver les tests ; CONNECTION_LOST : reprendre depuis le dernier commit et rapprocher l'opération en vol avant de la rejouer ; NO_COMPATIBLE_AVAILABLE_AGENT : conserver READY, aucun faux claim ; REVIEW_REQUIRED : ne pas fusionner.
Checkpoint : dépôt, branche, SHA d'entrée, identifiant W1, étape, références, résultat, limites, prochain geste ; SHA de sortie attesté par Git après publication, jamais auto-référencé. Les révisions mémoire/intake sont gérées par le mécanisme existant. Ne pas clôturer W1 avant validation de ses livrables et transition native autorisée.

## 5. Recette proposée
| ID | Scénario | Attendu |
|---|---|---|
| W1-T01 | client neuf minimal | squelette applicable, aucun état source transféré |
| W1-T02 | client existant personnalisé | fichiers et registres préservés |
| W1-T03 | seconde passe identique | zéro doublon, zéro écriture |
| W1-T04 | propriétaire concurrent | HOLD et preuve des deux références |
| W1-T05 | source inconnue | état UNOBSERVED, pas d'invention |
| W1-T06 | HEAD déplacé | refus avant mutation |
| W1-T07 | interruption après écriture | rapprocher Git, reprendre une seule fois |
| W1-T08 | tâche non admise | aucun claim ni activation |
| W1-T09 | référence ou dépendance invalide | rejet du candidat |
| W1-T10 | CI ou revue non validée | pas de fusion |
| W1-T11 | deux comptes autorisés / dépôt erroné | contrôle local et refus inter-dépôt |
| W1-T12 | reprise planifiée sans accès | blocage précis, aucune écriture |

Critère documentaire : matrice, séquence, deux cas, erreurs, reprise et critères explicites, reliés au registre existant. Critère logiciel ultérieur : tests exécutables sur fixtures réelles, CI exact SHA et preuves de comportement. Aucun scénario de recette W1 n'est déclaré exécuté par la seule rédaction du contrat. Après validation W1, qualifier W2 puis W3 et le cahier des charges RP-04 ; ne pas créer une queue parallèle.

## 6. Qualification documentaire — 16 décembre 2026
Preuves : PR #5, main 6ad4108a2d14c5fba36d61ad644af4899b50073e, Governance CI 49883491259 SUCCESS. Les critères documentaires de WORK-SPEC-W1-001 sont satisfaits par les sections 1–5 : entrées/sorties, deux parcours, propriétaires, erreurs, reprise et recette explicites. Cette qualification technique est réalisée par le contributeur ; aucune revue humaine indépendante ni recette fonctionnelle W1 exécutée n'est revendiquée. Le statut DONE ne concerne que la spécification documentaire. W2 devient la prochaine tâche READY, après publication de la transition.
