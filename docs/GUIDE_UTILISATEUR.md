# mBAE : guide utilisateur

Version 2.0.2 · macOS 15 Sequoia ou plus récent (Apple Silicon) · SKYRIM MAC TOOLKIT

mBAE ouvre les archives Bethesda (.bsa de Skyrim, .ba2 de Fallout 4 et Starfield), liste leur contenu et les extrait dans un dossier. Il lit les archives sans les modifier et n'en crée pas.

## Installation

1. Téléchargez le zip sur Nexus Mods ou dans les [releases GitHub](https://github.com/starbudweiser/mBAE/releases/latest), puis décompressez-le.
2. Placez `mBAE.app` dans votre dossier Applications.

Si l'ancienne `BAE.app` est encore installée, supprimez-la : pour macOS, mBAE est une autre appli. L'appli est signée et notarisée par Apple.

## La fenêtre

![Fenêtre de mBAE avec une archive de démonstration](img/archive-fr.png)

En haut, le bouton d'ouverture, puis le nom de l'archive, son format et le nombre de fichiers. Au milieu, la liste. En bas, la barre de progression, le message d'état et le bouton `EXTRAIRE TOUT`.

## Ouvrir une archive

Glissez un fichier .bsa ou .ba2 n'importe où sur la fenêtre, ou cliquez sur `Ouvrir une archive (.bsa / .ba2)`.

| Colonne | Contenu |
| --- | --- |
| Chemin du fichier | Emplacement dans l'archive |
| Taille brute | En Ko. Pour un BSA, la place occupée dans l'archive ; pour un BA2, la taille décompressée |
| Type d'archive | BSA ou BA2, avec (Comp) pour un fichier compressé et (Brut) sinon |

Un clic sur un titre de colonne trie la liste. Elle affiche au plus 2 500 fichiers, mais le compteur et l'extraction portent sur toute l'archive.

| Archive | Compression |
| --- | --- |
| BSA 103 et 104 | zlib |
| BSA 105 | LZ4 |
| BA2 GNRL et DX10 | zlib ou LZ4 (Starfield) |

## Extraire

1. Cliquez sur `EXTRAIRE TOUT`.
2. Choisissez un dossier ou créez-en un.
3. Attendez le message de fin.

![Extraction terminée](img/done-fr.png)

L'arborescence de l'archive est recréée dans la destination. Les fichiers de même nom sont remplacés sans question, donc un dossier vide est le choix le plus sûr. Fermer la fenêtre ou quitter arrête l'extraction, et les fichiers déjà écrits restent en place.

Pour les textures BA2 (DX10), mBAE reconstruit l'en-tête DDS. Les fichiers dont le chemin interne est absolu ou contient `..` ne sont pas extraits ; le message final les compte. Les fichiers dont les données sont tronquées ne sont pas écrits non plus : le message les signale à part, comme illisibles.

On ne peut pas extraire un fichier seul : extrayez tout, puis prenez celui qu'il vous faut.

## Messages

| Message | Signification |
| --- | --- |
| En attente | Aucune archive ouverte |
| Prêt pour l'extraction. | L'archive est lue |
| Extraction terminée | Fichiers extraits, et ignorés s'il y en a |
| Extraction terminée, avec des fichiers illisibles | Données tronquées : ces fichiers ne sont pas écrits ; retéléchargez l'archive |
| Archive vide. | Rien à extraire |
| Archive non reconnue | Ni un .bsa ni un .ba2 valide |
| Archive corrompue | Table ou données tronquées ; retéléchargez le fichier |
| Décompression impossible | Données invalides dans l'archive |
| Impossible de lire l'archive | Ouverture ou écriture impossible ; le détail suit |

## Langue et mises à jour

L'interface existe en français, anglais, espagnol et italien. Elle suit la langue du Mac, avec l'anglais par défaut. Le menu `Langue` permet de la changer.

mBAE cherche une nouvelle version sur GitHub au plus une fois par jour. La fenêtre propose `Installer et relancer`, `Plus tard` ou `Ignorer cette version`, et la signature est vérifiée avant l'installation. La commande `Rechercher les mises à jour…` du menu mBAE lance la recherche à la demande.

## Aide et licence

Aide sur le [Discord du Skyrim Mac Toolkit](https://discord.gg/jRS4rvynx6), bugs sur [GitHub Issues](https://github.com/starbudweiser/mBAE/issues). Licence MIT, fourni en l'état et sans garantie.
