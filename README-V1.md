# Chiaki Ultra pour Windows x64

**Portable Windows x64 compilé et vérifié le 15 décembre 2026.**
Ce kit construit Chiaki Ultra à partir du client open source [Chiaki-ng v1.10.1](https://github.com/chiaki-ng/chiaki-ng/releases/tag/v1.10.1). Il récupère les sources officielles nécessaires à la compilation et utilise son propre espace de réglages.

## Démarrage rapide

Si tu as l’archive portable, extrais-la et ouvre `portable\chiaki.exe`. Le dossier `portable` contient aussi les bibliothèques nécessaires au lancement.

### Première connexion

1. Choisis **Ajouter une console** depuis l’accueil. Allume ta PS5 et vérifie que le PC et la console sont sur le même réseau.
2. Sur la PS5, ouvre **Paramètres › Système › Lecture à distance**. Active la lecture à distance et choisis **Associer le périphérique**. Tu peux consulter le [guide PlayStation](https://www.playstation.com/fr-fr/support/games/playstation-remote-play-on-pc-and-mac/).
3. Dans Ultra, sélectionne ta console. Utilise **Connexion PSN** si tu as besoin de l’identifiant du compte. Le code de liaison affiché sur la console comporte huit chiffres. Le second code à quatre chiffres concerne les profils verrouillés.
4. Si la console reste introuvable, **Saisir une adresse** permet d’entrer son adresse IP. Sélectionne ensuite la ligne créée dans **Consoles**.

Le bouton **Importer** permet de choisir une sauvegarde Chiaki-ng. L’ajout d’un raccourci Steam et la configuration PSN restent disponibles dans **Réglages**.

### Accessibilité et commandes

Ouvre le pictogramme en forme de personne près du point d’interrogation, ou **Réglages › Accessibilité**. Les trois options sont indépendantes et mémorisées sur ce PC. Elles permettent d’agrandir le texte des menus Ultra de 21 %, de renforcer le contraste ou de réduire les animations. Les anciens panneaux de Chiaki-ng conservent une partie de leur présentation et certains termes en anglais.

- Utilise les flèches ou **Tab** pour naviguer, **Entrée** ou **Espace** pour valider et **Échap** pour revenir. **F2** ouvre directement la saisie de l’adresse.
- À la manette, utilise la croix directionnelle, le bouton inférieur pour valider et le bouton de droite pour revenir.
- **Profils de jeu** permet de comparer les cinq profils. Il faut confirmer **Appliquer et relancer** pour changer les performances. **Restaurer et relancer** rétablit le dernier point enregistré pour la configuration active.

Les illustrations sont intégrées dans l’exécutable. Les transitions du menu sont courtes, sans animation décorative en boucle. L’accueil est retiré quand le lecteur prend sa place. Cette refonte conserve les réglages vidéo, audio, réseau et le moteur de streaming de la version Ultra précédente.

## Fonctions du kit

- Accueil natif Qt/QML, détection des consoles, import de profil, aide à l’association, options d’accessibilité et accès direct aux réglages avancés.
- Cinq profils PS5 LAN, appliqués aux réglages du moteur (résolution, FPS, codec, débit, rendu, zero-copy, direct mapping, VSync, mixage, buffer audio). Chaque profil de configuration conserve son propre point de restauration. Le changement de profil Ultra et la restauration redémarrent l’application.
- Enregistrement facultatif des statistiques du client à 1 Hz par blocs de 60 mesures, rapports JSON locaux et recommandation basée sur les pertes et l'âge de l'image en attente. Enregistrement désactivé par défaut. Les blocs incomplets sont abandonnés. Un outil Python compare les blocs (P95, pertes, débit, profondeur moyenne, différences de compteurs si monotones).
- Mode expérimental de test sans débordement de la file d'images, via le réglage de diagnostic déjà prévu dans Chiaki-ng. Ne pas le confondre avec une optimisation garantie.
- Stockage des réglages séparé (`ChiakiUltra` au lieu de `Chiaki`). Pas de copie automatique des secrets, pas de télémétrie distante.

## Compilation sous Windows 10/11 x64

1. Télécharger et installer **MSYS2** depuis https://www.msys2.org/ (installation standard dans `C:\msys64`). Choisir le terminal **MSYS2 MINGW64**, et non UCRT64.
2. Mettre à jour l'environnement avec `pacman -Syu`. Si le terminal demande de se fermer, le rouvrir et répéter `pacman -Syu` jusqu'à la fin des mises à jour.
3. Extraire cette archive, de préférence dans un chemin court sans espaces, par exemple `C:\Chiaki-Ultra`. Ouvrir MINGW64 et exécuter :

   ```bash
   cd /c/Chiaki-Ultra
   bash build.sh
   ```

   Le script installe les dépendances dans MSYS2, récupère les sources officielles et les sous-modules Windows, applique les modifications, compile et exécute la suite de tests native. Il crée ensuite le dossier portable. Prévois une connexion Internet, de l’espace disque et un environnement MSYS2 x64 dédié. FFmpeg provient de la publication `latest` référencée par [le workflow MSYS2 de Chiaki-ng v1.10.1](https://github.com/chiaki-ng/chiaki-ng/blob/v1.10.1/.github/workflows/build-msys2.yml).
4. Ouvre `portable\chiaki.exe` après la compilation. En cas d’échec, corrige la première erreur puis relance `bash build.sh` pour reprendre sur la même copie des sources. Déplace un dossier `portable` déjà présent avant de reconstruire.

### Si tu as déjà le dépôt

Depuis une copie dédiée sur le tag officiel `v1.10.1`, exécute `python prepare.py CHEMIN_DU_DEPOT`. Le script valide le commit, les 17 fichiers ciblés, les deux nouvelles images et leurs points d’insertion avant toute écriture. Une deuxième exécution accepte les modifications Ultra déjà appliquées si elles correspondent exactement. Vérifie le résultat avec `git diff`.

Pour exécuter les tests du kit, utilise `python -m unittest discover -s tests -v`. La suite d’interface requiert `qmltestrunner` de Qt 6 dans le PATH ou la variable `QMLTESTRUNNER` pointant sur l’exécutable. Elle utilise des données simulées et fonctionne hors ligne. Le test du formulaire d’association utilise en plus les sources préparées dans `upstream-v1.10.1`.

## Importer ta PS5 déjà appairée

Dans Chiaki-ng, exporte ton profil depuis les réglages de configuration. Dans Ultra, ouvre **Importer**, sauvegarde ton profil si nécessaire, puis sélectionne le fichier `.ini`. Ce fichier peut contenir des clés d’appairage et des jetons PSN. Garde-le privé. L’import peut remplacer une configuration existante du même nom.

## Profils de départ pour Ryzen 5 9600X / RX 7900 XT / écran 1440p 360 Hz

| Profil | Source | Débit initial | Rendu | Livraison | VSync | Buffer audio demandé |
|---|---|---:|---|---|---|---:|
| Ultra réactif | 720p60 SDR | 12 Mb/s | Fast | Direct | Non | 40 ms |
| Compétitif | 1080p60 SDR | 20 Mb/s | Fast | Direct | Non | 50 ms |
| Équilibré | 1080p60 SDR | 25 Mb/s | Default | Direct | Oui | 60 ms |
| Cinématique SDR | 1080p60 SDR | 30 Mb/s | Spatial avancé | File | Oui | 80 ms |
| Cinématique HDR | 1080p60 HDR | 30 Mb/s | Spatial avancé | File | Oui | 80 ms |

Tous demandent Vulkan, décodage automatique et zero-copy ; le choix réellement utilisé dépend de la compatibilité des pilotes et du moteur. Ce sont des points de départ, pas des résultats mesurés. Les profils ne modifient pas les paramètres PS4 ou les profils PS5 hors domicile ; certains paramètres globaux de rendu/audio concernent cependant toutes les sessions. HDR nécessite un écran et un chemin HDR compatibles. En cas d'écran noir, utiliser `portable\chiaki.exe --opengl` (option officielle) et choisir SDR. Si l'audio craque, augmente le buffer. Ne force pas un décodeur si le mode Auto est stable. L'original reste disponible pour comparaison.

## Mesurer avant d'optimiser

- PS5 et PC idéalement sur Ethernet, DualSense en USB, même scène, mêmes conditions HDR, mêmes paramètres d'affichage, débit et résolution pour les comparaisons de moteur. Évite les téléchargements simultanés.
- Dans Diagnostic, active l'enregistrement. Joue au moins 3 minutes pour obtenir plusieurs blocs de 60 mesures. Le dossier exact apparaît dans le diagnostic. Les rapports contiennent les paramètres locaux PS5 demandés et le backend actif, pas forcément le codec/décodeur effectivement utilisé. Ne les utilise pas pour comparer des sessions distantes sans relever les paramètres distants à part.
- Dans PowerShell avec Python installé, `python compare.py "CHEMIN_DES_RAPPORTS"` résume chaque rapport valide et signale les fichiers illisibles sur la sortie d’erreur. Le code de sortie vaut `1` si un chemin ne fournit aucun rapport ou si un fichier est invalide. La moyenne de perte porte sur les mesures échantillonnées. Les compteurs non monotones donnent un delta inconnu.
- Test A/B de l'option expérimentale : fermer Ultra, lancer `powershell -NoProfile -File .\Launch-Ultra.ps1` pour la référence, puis `powershell -NoProfile -File .\Launch-Ultra.ps1 -NoOverflow` pour désactiver le débordement de la file upstream. Le booléen `pendingOverflowDisabledByLauncher` identifie les blocs lancés avec `-NoOverflow`. Tester surtout en mode file vidéo, l'option peut être sans effet en direct mapping. Si les pertes/saccades augmentent, revenir au mode normal. Si les scripts PowerShell sont bloqués, lancer simplement l'exécutable pour le mode normal.
- L'âge P95 de l'image en attente est un indicateur interne, pas le ping ni la latence manette-écran. Pour mesurer celle-ci, filmer un bouton de la manette et l'écran simultanément à haute cadence et comparer une série d'appuis dans des conditions identiques. Les statistiques natives en jeu sont optionnelles et peuvent avoir un faible coût.

## Limites / prochaines validations

Ce kit de développement conserve le moteur de streaming de Chiaki-ng. Il n’inclut ni installateur signé ni système de mise à jour. Le conseil de profil utilise des seuils sur les mesures locales. Le débit ne change pas automatiquement en cours de jeu. Le kit ne mesure pas directement la latence manette-écran, le temps GPU, le temps de décodage ou la gigue réseau.

Les tests sur Windows couvrent la compilation MSYS2, le lancement du portable, les commandes clavier et souris ainsi que l’ouverture directe de l’onglet Flux. Le moteur passe 122 tests natifs et en ignore un. Les 7 vérifications Python passent, dont la suite Qt Quick Test pour les menus et le formulaire. Le jeu de tests couvre cinq tailles de fenêtre avec et sans texte agrandi. Les hôtes, les comptes et les codes d’association y sont simulés. La compatibilité avec les lecteurs d’écran Windows reste à vérifier.

Aucune PS5 n’a été détectée pendant l’essai. L’appairage, le streaming local et PSN, les mesures en jeu, le HDR, H.265 et le zero-copy en session, l’audio et la manette restent à vérifier sur la console. Les gains de latence ou de performances restent à mesurer.

## Provenance et licence

Base : https://github.com/chiaki-ng/chiaki-ng/tree/v1.10.1 (GPL-3.0). Le build conserve le fichier `COPYING` upstream. Les modifications distribuées ici sont sous GPL-3.0-or-later ; voir `LICENSE.txt`. Si tu redistribues des binaires modifiés, respecte les obligations de fourniture du code source correspondant, de notices et des licences des dépendances. Ce projet n'est ni officiel ni affilié à Sony ou aux mainteneurs de Chiaki-ng.
