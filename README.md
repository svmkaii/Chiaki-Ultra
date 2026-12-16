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
Le timer QML collecte 60 échantillons valides à intervalle nominal de 1 s. Les rapports locaux JSON sont écrits atomiquement dans AppLocalDataLocation/benchmarks (chemin journalisé). Aucun rapport incomplet, aucune clé PSN. Les métriques existantes upstream sont utilisées, pas des mesures GPU ou de latence physique. La configuration effective est indisponible dans ce format initial; annoter manuellement les conditions A/B. Ne pas comparer des rapports de configurations inconnues comme preuve de gain. Utiliser compare.py.

## Upscaling GPU existant
Dans les réglages de rendu upstream, choisir le preset personnalisé et FSR, ou High Quality Spatial / Advanced Spatial (FSRCNNX, FSR en repli pour un faible facteur). Le hook spatial est sélectionné seulement si le facteur dépasse 1.0; FSRCNNX nécessite au moins 1.2. La résolution cible dépend de la surface affichée. Pour un flux 1080p60 sur écran 1440p, comparer FSR et rendu rapide, Vulkan et décodage Auto, zero-copy si compatible. Aucune preuve de gain matériel à ce stade. Ne pas confondre 60 images source avec 360 Hz écran.

## Limites
Reconstruction native et instrumentation initiale seulement. Pas de nouveau moteur FSR, de mesure GPU, de récupération automatique, de tuner, ni de réduction mesurée de latence. L'interface upstream et ses fonctions restent la base; espace de réglages V2 distinct. Le script prepare.py V1 est conservé pour restaurer les fichiers originaux lorsqu'ils seront disponibles.
