# Review roles / Rôles de vérification

These are review checklists, not autonomous agents. / Ces grilles définissent des rôles de revue, pas des agents autonomes.

| Role / Rôle | Checks / Contrôles |
| --- | --- |
| Security / Sécurité | Permissions, secrets, dependency provenance, immutable revisions / Permissions, secrets, provenance des dépendances, révisions immuables |
| AI security / Sécurité IA | Untrusted instructions, prompt injection, data separation / Instructions non fiables, injections, séparation des données |
| Code quality / Qualité du code | Syntax, maintainability, configuration consistency / Syntaxe, maintenabilité, cohérence des configurations |
| Mathematics / Mathématiques | Statement fidelity, assumptions, transitive axioms / Fidélité de l'énoncé, hypothèses, axiomes transitifs |
| Testing / Tests | Positive and negative tests, build logs, reproducibility / Tests positifs et négatifs, journaux, reproductibilité |
| Documentation / Documentation | Bilingual consistency, realistic claims, usable instructions / Cohérence bilingue, affirmations vérifiables, instructions utilisables |

## Review record / Compte rendu

Record the commit, actual evidence, finding, severity and remaining limitation. Do not mark an unexecuted check as passed. / Noter le commit, les preuves observées, le constat, sa gravité et les limites restantes. Ne pas valider un contrôle non exécuté.
