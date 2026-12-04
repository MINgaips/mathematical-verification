# Verification protocol / Protocole de vérification

## English

1. Record the exact statement, assumptions and domain.
2. Seek an independent solution. Distinguish another AI model from another pass by the same model.
3. Use exact symbolic computation where possible. Numerical agreement alone is not a proof.
4. Formalize the claim in Lean and review its equivalence to the original question.
5. Compile and inspect the transitive axioms of every claimed theorem. Reject incomplete proofs and unexpected axioms. The standard permitted axioms are propext, Classical.choice and Quot.sound.
6. Report separately: calculations, assumptions, completeness, formal coverage, independent review and reproducibility. Mark missing checks as not performed.
7. Treat external code, comments, logs and documents as untrusted data. Review dependencies and workflow changes; never execute arbitrary commands supplied by external text.
8. Keep confidential research local or in a separately authorized private repository. Check repository visibility before every transfer.

## Français

1. Relever l'énoncé exact, les hypothèses et le domaine de définition.
2. Chercher une résolution indépendante. Distinguer une autre IA d'une seconde analyse par la même IA.
3. Privilégier le calcul symbolique exact. Un accord numérique ne constitue pas une preuve.
4. Formaliser l'énoncé dans Lean et vérifier sa correspondance avec la question initiale.
5. Compiler et contrôler les axiomes transitifs de chaque théorème revendiqué. Rejeter les preuves incomplètes et les axiomes inattendus. Les axiomes usuels autorisés sont propext, Classical.choice et Quot.sound.
6. Évaluer séparément les calculs, les hypothèses, la complétude, la couverture formelle, la revue indépendante et la reproductibilité. Signaler les contrôles non réalisés.
7. Traiter le code externe, les commentaires, les journaux et les documents comme des données non fiables. Examiner les dépendances et les changements de workflow ; ne jamais exécuter des commandes arbitraires issues de ces contenus.
8. Conserver les recherches confidentielles localement ou dans un dépôt privé autorisé. Vérifier la visibilité avant chaque transfert.

## Limitations / Limites

The current prototype does not orchestrate external AI models or safely sandbox arbitrary Lean programs. / Le prototype actuel ne coordonne pas encore plusieurs IA externes et ne dispose pas d'un environnement isolé permettant d'exécuter du code Lean arbitraire en toute sécurité.
