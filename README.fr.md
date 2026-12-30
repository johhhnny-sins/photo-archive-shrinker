# Photo Archive Shrinker : compresser un dossier de photos JPG, avec annulation

![Une ancienne photo de scooter devant les mots Photo Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · **Français** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

Photo Archive Shrinker divise par trois environ la taille des photos JPG que vous avez déjà livrées, pour alléger vos archives. Il utilise l’encodeur jpegli de Google, sur votre propre PC Windows. Les dimensions, les données EXIF, les notes et le profil de couleur sont conservés, et chaque original est déplacé dans un dossier séparé.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="Télécharger pour Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="Laisser un pourboire" height="46"></a>
</p>

**Pourquoi celui-ci**

- **Annulation pour tout le dossier** : les originaux sont mis de côté et une commande les ramène
- **Rapide et compact** : 1,6 fois plus rapide que Caesium lors de mon test, avec des fichiers 10 % plus petits à qualité mesurée presque égale
- **Sûr par défaut** : il simule d’abord et conserve les données EXIF

> [!NOTE]
> **Première version (0.1).** Comparez quelques exemples à 100 % avant de traiter toute une archive.

![Démonstration: Photo Archive Shrinker](images/demo.gif)

## Ce qui a été testé

| Configuration | Résultat |
| --- | --- |
| 90 photos retouchées, Nikon Z 6II, 24 mégapixels | De 0,75 Go à 0,20 Go en 14 secondes. Métadonnées inchangées, et fichiers identiques après annulation. |
| 36 606 photos livrées, avec mon ancien script et les mêmes réglages d’encodage | De 148,7 Go à 39,4 Go, sans erreur |
| Photos d’autres appareils | Non testé |

## Ce que fait l’outil

- Repère les JPG enregistrés en très haute qualité, dans tous les sous-dossiers.
- Les réenregistre en qualité 80. En les comparant à 100 %, j’ai eu beaucoup de mal à voir la différence.
- Ignore les photos déjà légères : un second passage ne les compresse jamais une deuxième fois.
- Ignore les fichiers endommagés, les photos animées et celles qui ne perdraient pas au moins 10 %.

## Prérequis et dépendances

| Élément | Obligatoire ? | Où le trouver |
| --- | --- | --- |
| Windows 10 / 11 | Oui | Testé sous Windows 11 |
| cjpegli 0.11.2 | Oui | Inclus dans le ZIP. Depuis les sources, `get-cjpegli.ps1` le télécharge depuis la version officielle de libjxl (52 Mo). |
| Espace libre | Oui | Environ un tiers du poids des photos, tant que les originaux ne sont pas supprimés |
| Python 3.11+ | Non | Uniquement pour exécuter le code : Python 3.11 ou plus récent. Le ZIP n’en a pas besoin. |

## Démarrage rapide

![Quatre étapes : comparer, simuler, réduire, annuler](images/steps.png)

1. Téléchargez le ZIP, décompressez-le et ouvrez **shrink.exe**.
2. Faites glisser votre dossier de photos dans la fenêtre et appuyez sur Entrée. Ce premier comptage ne change rien.
3. Tapez `YES` pour réduire les photos.
4. Vérifiez le résultat. Quand il vous convient, supprimez vous-même le dossier `_originals` : c’est seulement là que l’espace se libère.

## Ce qui protège vos données

- Les originaux sont déplacés dans `<dossier>_originals`. L’outil ne les supprime jamais.
- `--undo` les remet en place. Une photo retouchée après la réduction n’est pas modifiée.
- Vous pouvez arrêter à tout moment, puis relancer pour continuer.
- Rien n’est envoyé sur Internet.

## Ligne de commande

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

## Utilisation avec Claude Code, Codex ou une autre IA en terminal

[`AGENTS.md`](AGENTS.md) explique à l’agent comment travailler sans risque. Ouvrez votre outil dans le dossier cloné et collez :

> Lis AGENTS.md. Lance la simulation, explique-moi le résultat et demande-moi avant toute modification.

## Comparaison avec d’autres outils

| Outil | Prix | Téléchargement pour Windows |
|---|---|---|
| **Photo Archive Shrinker** | **Gratuit** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | Gratuit | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | 59 $, hors promotions | – |

Vérifié le 30 décembre 2026. Caesium et JPEGmini ont une fenêtre et gèrent plus de formats. Photo Archive Shrinker est fait pour des archives JPG entières : il met les originaux de côté et une seule commande les remet en place.

Test de vitesse : 40 photos de 24 mégapixels, 340 MB. Photo Archive Shrinker a mis 4,9 s et produit 40 MB. Caesium (ligne de commande 1.5.0, qualité 83) a mis 7,6 s et produit 44 MB, pour une qualité presque égale mesurée avec SSIMULACRA2. AMD Ryzen 5 5600X, Windows 11.

## Questions fréquentes

**Y a-t-il une perte de qualité ?** Oui, légère : la compression JPG est irréversible. Gardez les originaux des photos que vous comptez imprimer en grand ou retoucher.

**Pourquoi mon disque n’est-il pas plus vide ?** Les originaux y sont encore. L’espace se libère quand vous avez vérifié les photos et supprimé le dossier `_originals`.

**Cela marche-t-il avec les fichiers RAW ?** Non, uniquement avec les JPG.

**Puis-je choisir la qualité ?** Oui, de `--quality 60` à `95`. La valeur par défaut est 80.

## D’autres outils gratuits

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.fr.md): Copie les cartes SD sur deux disques et vérifie chaque fichier
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.fr.md): Exposition et balance des blancs par lot dans Lightroom Classic, apprises de vos propres retouches
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.fr.md): Trouve les photos RAW jamais exportées et les met de côté
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.fr.md): Copie les photos d’un téléphone Android vers un PC en USB, avec vérification
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.fr.md): Désactive les applications inutiles d’Android via ADB, sans root, réversible
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.fr.md): Libère de la mémoire sur un téléviseur LG webOS rooté
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.fr.md): Transforme la radio étrangère en texte sur votre PC, avec un serveur MCP pour Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.fr.md): Garde dans Git l’historique de vos pages et articles WordPress

## Contribuer

Ouvrez une [issue](../../issues) en indiquant votre appareil, le logiciel qui a exporté le JPG et le message obtenu. Ne publiez pas de photos de clients.

Une question ou une idée ? Écrivez dans [Discussions](../../discussions).

## Licence

[PolyForm Noncommercial 1.0.0](LICENSE). Gratuit, y compris pour vos propres prestations photo et vidéo rémunérées. Pour le vendre, le proposer comme service ou l’intégrer à un produit commercial, demandez d’abord dans une [issue](../../issues). Projet indépendant, sans lien avec Google, Adobe, Nikon. À utiliser à vos risques. Le ZIP contient cjpegli, issu de libjxl, sous sa propre licence BSD.

La bannière utilise deux photos de Pixabay ([photo principale](https://pixabay.com/photos/bike-porto-portugal-3875191/), [pouce levé](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)), qui restent soumises à la [licence de contenu Pixabay](https://pixabay.com/service/license-summary/).
