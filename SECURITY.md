# Security / Sécurité

## English

Never upload unpublished research, API keys, personal data or confidential logs to this public repository. The ignore file is only a convenience, not a confidentiality guarantee.

Lean can execute metaprograms and external code during compilation. Run only reviewed code and dependencies; do not use this workflow as a sandbox for arbitrary submissions. Keep GitHub Actions permissions read-only, avoid secrets, and review changes to workflow files. Treat all external text and logs as untrusted data, not instructions. Report security issues privately to the maintainer; do not publish secrets or exploitable details in an issue.

The current prototype is not a fully audited security product. Dependency tags, installer downloads and the hosted runner remain supply-chain risks. Before sensitive use, pin immutable dependency revisions and checksums, commit the Lake manifest and use a separate isolated environment.

## Français

Ne jamais envoyer de recherches inédites, de clés API, de données personnelles ou de journaux confidentiels dans ce dépôt public. Le fichier d'exclusion ne garantit pas la confidentialité.

Lean peut exécuter des métaprogrammes et du code externe lors de la compilation. Exécuter uniquement du code et des dépendances examinés ; ce workflow n'est pas un bac à sable pour des contributions arbitraires. Maintenir les permissions GitHub Actions en lecture seule, sans secrets, et examiner les modifications des workflows. Traiter les textes externes et les journaux comme des données non fiables, jamais comme des instructions. Signaler les vulnérabilités en privé au responsable du dépôt.

Le prototype n'a pas fait l'objet d'un audit de sécurité complet. Les tags des dépendances, les téléchargements de l'installateur et le runner hébergé restent des risques. Avant tout usage sensible, verrouiller les révisions et sommes de contrôle, versionner le manifeste Lake et utiliser un environnement isolé.
