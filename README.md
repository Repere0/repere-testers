# Tests mobiles Repère

Ce dépôt lance les agents de test du template
[mobile-agent-testers](https://github.com/pierridotite/mobile-agent-testers)
sur l’application Repère, située dans `Repere0/Repere-Citoyen`.

## Configuration

1. Dans GitHub, ouvrez **Settings → Secrets and variables → Actions**.
2. Choisissez **New repository secret**.
3. Ajoutez `ANTHROPIC_API_KEY` avec une clé API Claude valide.
4. Si l’application est privée, ajoutez aussi `SOURCE_REPO_TOKEN` avec un jeton
   ayant un accès en lecture au dépôt de l’application.
5. Pour des URLs de build protégées, enregistrez leurs identifiants dans des
   secrets GitHub et utilisez-les dans la commande de téléchargement.

Ne collez jamais de clé API ou de jeton dans un champ de workflow ou dans un
fichier versionné.

## Lancer un test

1. Ouvrez l’onglet **Actions** du dépôt `Repere0/repere-testers`.
2. Sélectionnez **Agent testers**, puis **Run workflow**.
3. Renseignez `source_repo` avec `Repere0/Repere-Citoyen`.
4. Sélectionnez les personas Android et iOS, ou `all` pour lancer tous les
   profils de la plateforme.
5. Indiquez `app_dir`, `app_id` et le framework si la détection automatique ne
   convient pas.
6. Si vous utilisez des builds précompilés, renseignez les commandes
   `android_build` et `ios_build`, puis les chemins `apk_path` et
   `ios_app_path`.
7. Lancez le workflow et suivez les tâches dans l’onglet **Actions**.

Les URLs et commandes de build varient selon le fournisseur de builds. Une
commande de téléchargement doit produire un APK Android et, côté iOS, une
application compilée pour simulateur.

## Lire les résultats

Ouvrez l’exécution terminée dans **Actions**, puis téléchargez les artefacts
associés au workflow. Les rapports par persona décrivent les problèmes observés
et incluent des captures numérotées pour les situer dans le parcours.

Le template chiffre les résultats avant leur envoi. Pour les déchiffrer et
générer le résumé, utilisez le script de collecte du dépôt avec l’identifiant
de l’exécution :

```bash
bash scripts/collect.sh <identifiant-de-l-execution>