# NEXT_ACTION — Point de reprise unique

```text
NEXT_ACTION = SPECIFY_ARRIVAL_AUDIT_RECONCILIATION_WORKFLOW
STATE = READY
WORK_ITEM = WORK-SPEC-W2-001
```

W1 documentaire est clôturé après publication PR #5 au SHA 6ad4108a2d14c5fba36d61ad644af4899b50073e, CI [49883491259](https://github.com/chainsolutions-wealthtech/Looping-/actions/runs/49883491259) SUCCESS. W1 n'est pas implémenté.

## Action W2
Spécifier arrivée, audit, réconciliation : portes A/B séparées, identité et HEAD, permissions, contexte, inventaire, source/projet client, risques et écarts, liaisons existantes, décisions de reprise et conditions d'arrêt. Réutiliser W1, BASELINE, SOURCE_OF_TRUTH, WORK_METHOD, WORKFLOW_MAPPING et les routeurs présents. Documentation seulement. Ne pas créer de session, claim, reçu ou runtime.

## Done when
Contrat W2 versionné, préconditions, entrées/sorties, deux portes distinctes, cas de refus, état inconnu, HEAD déplacé, preuves et reprise. CI applicable au SHA exact, relecture Git et autorité réelle ; transition native documentée. W3 ne devient READY qu'après clôture W2 et contrôle de ses propres prérequis.

## Promotion des successeurs
PENDING n'est pas une tâche admise. Vérifier dépendances DONE, résultats et critères, absence de claim concurrent, identité et permissions, portée et autorité de la prochaine opération. Promouvoir uniquement le prochain lot admissible dans la file native et mettre à jour le pointeur/checkpoint de façon cohérente. Si un gate manque, conserver PENDING/BLOCKED et tracer le motif. Aucun travail externe, merge nécessitant revue, déploiement ou droit n'est déduit de ce plan. GRT #347 et PR #2 gardent leur propriétaire. L'automatisation horaire n'est pas un agent GACR admis.
