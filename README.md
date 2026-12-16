# Chiaki Ultra V2 — développement
Cette branche est une reconstruction minimale à partir de Chiaki-ng v1.10.1 (GPL-3.0). Les ressources Ultra V1 originales manquent; le tableau de bord V1 n'est pas restauré. Voir [README V1](README-V1.md) pour les spécifications historiques (pas une description de V2).

## Compilation Windows x64 (à valider)
Installer MSYS2, mettre à jour avec pacman -Syu, ouvrir MINGW64 puis exécuter `bash build.sh`. Le script clone le commit upstream vérifié, applique le patch natif V2 et lance CTest avant de déployer portable/chiaki.exe. Les dépendances MSYS2 et FFmpeg latest ne sont pas verrouillées: recette non hermétique. Aucune compilation Windows confirmée à ce stade. Ne pas redistribuer le binaire sans sources et notices correspondantes.

## Diagnostic
Lancer depuis PowerShell :
```powershell
$env:CHIAKI_ULTRA_BENCHMARK = "1"
.\portable\chiaki.exe
Remove-Item Env:CHIAKI_ULTRA_BENCHMARK
```
Le timer QML collecte 60 échantillons valides à intervalle nominal de 1 s. Les rapports locaux JSON sont écrits atomiquement dans AppLocalDataLocation/benchmarks (chemin journalisé). Aucun rapport incomplet, aucune clé PSN. Les métriques existantes upstream sont utilisées, pas des mesures GPU ou de latence physique. Les rapports contiennent les réglages demandés, le backend graphique actif et une durée monotone observée. Le décodeur effectif et le temps GPU restent indisponibles; annoter les conditions A/B. Un changement de réglages observé réinitialise le bloc. Ne pas comparer des rapports de configurations inconnues comme preuve de gain. Utiliser compare.py.

## Upscaling GPU existant
Dans les réglages de rendu upstream, choisir le preset personnalisé et FSR, ou High Quality Spatial / Advanced Spatial (FSRCNNX, FSR en repli pour un faible facteur). Le hook spatial est sélectionné seulement si le facteur dépasse 1.0; FSRCNNX nécessite au moins 1.2. La résolution cible dépend de la surface affichée. Pour un flux 1080p60 sur écran 1440p, comparer FSR et rendu rapide, Vulkan et décodage Auto, zero-copy si compatible. Aucune preuve de gain matériel à ce stade. Ne pas confondre 60 images source avec 360 Hz écran.

## Profils de départ
Dans Réglages, près du Render Preset, choisir un profil puis Appliquer et relancer (hors session). Extreme Competitive : 720p60, 12 Mb/s, Fast; Competitive Quality : 1080p60, 20 Mb/s, Custom FSR; Balanced Ultra : 1080p60, 25 Mb/s, FSRCNNX8; Cinematic Ultra : 1080p60, 30 Mb/s, FSRCNNX16. Tous demandent H.265 SDR et zero-copy, les trois premiers demandent Direct Mapping. VSync sur les deux derniers. Les profils modifient la configuration active V2 et le rendu global; noter les réglages avant application. Le mode Custom conserve les autres réglages personnalisés. Les gains sont à mesurer; aucune garantie de backend actif.

## Limites
Reconstruction native et instrumentation initiale seulement. Pas de nouveau moteur FSR, de mesure GPU, de récupération automatique, de tuner, ni de réduction mesurée de latence. L'interface upstream et ses fonctions restent la base; espace de réglages V2 distinct. Le script prepare.py V1 est conservé pour restaurer les fichiers originaux lorsqu'ils seront disponibles.
