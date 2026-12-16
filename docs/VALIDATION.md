# Validation V2 (état initial)
## Audit ciblé
Upstream v1.10.1: gui/src/qmlmainwindow.cpp contient select_spatial_hook (FSR, FSRCNNX8/16) et pendingFrameOverflowEnabled. lib/src/ffmpegdecoder.c crée ou réutilise un contexte matériel FFmpeg. Les chemins de décodage, présentation et feedback ne sont pas modifiés tant que les mesures de référence ne sont pas disponibles. Le patch V2 conserve le moteur et l'UI upstream, avec nom, accent et collecte facultative.
## Tests
python -m unittest discover -s tests -v
Les entrées de ces tests sont synthétiques et ne représentent pas des performances PS5.
## Matériel
Sur Ethernet, scène fixe, DualSense USB, mêmes résolution source, SDR/HDR, bitrate et fréquence écran, effectuer au moins trois sessions par configuration, en alternant A/B. Comparer les distributions, en particulier P95 et P99 de pendingMs, ainsi que les pertes et les compteurs d'abandon; noter les réglages effectifs manuellement. Les métriques sont échantillonnées nominalement à 1 Hz et ne capturent pas tous les pics par image.
Pour la latence manette-écran, filmer la manette et l'écran simultanément avec une caméra haute fréquence, compter les images entre appui visible et changement visuel, multiplier par 1000/fps caméra. Répéter au moins 30 fois par mode et conserver les résultats bruts. Ne pas assimiler pendingMs à cette latence.
## Restauration
Fermer V2 et rouvrir Chiaki-ng / V1. V2 a son espace de réglages distinct. Ne pas publier des fichiers de profil .ini ou des rapports contenant des données privées. Ne pas appliquer de réglages système.
## Statut
Pas de compilation Windows ni de mesure GPU/PS5 confirmées au moment de ce commit. Le workflow est une tentative de compilation de développement, pas une livraison validée.
