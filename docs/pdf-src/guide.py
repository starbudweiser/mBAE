"""mBAE, document « Guide d'utilisation » (FR | EN)."""
from socle_pdf import *

d = Doc("guide", ("Guide d'utilisation", "User guide"), "cover-guide.jpg")
d.cover(("Installer mBAE, ouvrir une archive, extraire ses fichiers et comprendre les messages de l'appli.",
         "Install mBAE, open an archive, extract its files and understand the app's messages."))
d.toc()

# 1
d.opener("1", ("Prise en main", "Getting started"),
         ("Installer l'appli et reconnaître la fenêtre.", "Install the app and get to know the window."),
         "start.jpg", ("Démarrer", "Start"))

d.add(title(("Démarrer", "Start"), ("Installation", "Installation")) +
      steps([("Téléchargez le zip sur Nexus Mods ou dans les releases GitHub, puis décompressez-le.",
              "Download the zip from Nexus Mods or from the GitHub releases, then unzip it."),
             ("Placez <b>mBAE.app</b> dans votre dossier <b>Applications</b>.",
              "Move <b>mBAE.app</b> to your <b>Applications</b> folder."),
             ("Ouvrez l'appli. Elle suit la langue du Mac : français, anglais, espagnol ou italien, et l'anglais pour toute autre langue.",
              "Open the app. It follows your Mac's language: English, French, Spanish or Italian, and English for any other language.")]) +
      note(("Il faut macOS 15 Sequoia ou plus récent sur un Mac Apple Silicon. Si l'ancienne <b>BAE.app</b> est encore dans Applications, supprimez-la : pour macOS, mBAE est une autre appli.",
            "You need macOS 15 Sequoia or later on an Apple Silicon Mac. If the old <b>BAE.app</b> is still in Applications, remove it: macOS treats mBAE as a different app.")) +
      shot("vide", ("La fenêtre au premier lancement.", "The window at first launch."), width="78%"),
      ("Démarrer", "Start"))

d.add(title(("Fenêtre", "Window"), ("La fenêtre principale", "The main window")) +
      shot_marked("archive", [(2, 9.5), (61, 9.5), (22, 17), (50, 88.6), (22, 95), (80, 95)],
            [("Ouvrir une archive.", "Open an archive."),
             ("Nom de l'archive, format et nombre de fichiers.", "Archive name, format and file count."),
             ("Liste des fichiers. Un clic sur un titre de colonne la trie.", "File list. Click a column title to sort it."),
             ("Barre de progression.", "Progress bar."),
             ("Message d'état.", "Status message."),
             ("Extraire toute l'archive.", "Extract the whole archive.")]),
      ("Démarrer", "Start"))

# 2
d.opener("2", ("Ouvrir et lire", "Open and read"),
         ("Charger une archive et lire le tableau.", "Load an archive and read the table."),
         "read.jpg", ("Archives", "Archives"), right=True)

d.add(title(("Archives", "Archives"), ("Ouvrir une archive", "Opening an archive")) +
      bullets([("Glissez un fichier .bsa ou .ba2 n'importe où sur la fenêtre.", "Drag a .bsa or .ba2 file anywhere onto the window."),
               ("Ou cliquez sur « Ouvrir une archive (.bsa / .ba2) » et choisissez le fichier.", "Or click “Open an archive (.bsa / .ba2)” and pick the file."),
               ("Ouvrir une autre archive remplace la liste affichée.", "Opening another archive replaces the list.")]) +
      h3(("Les colonnes", "The columns")) +
      table((["Colonne", "Contenu"], ["Column", "Content"]),
            [(["Chemin du fichier", "Emplacement du fichier dans l'archive"], ["File path", "Where the file sits inside the archive"]),
             (["Taille brute", "Taille en Ko. Pour un BSA, c'est la place occupée dans l'archive ; pour un BA2, la taille décompressée"], ["Raw size", "Size in KB. For a BSA, the space taken inside the archive; for a BA2, the unpacked size"]),
             (["Type d'archive", "BSA ou BA2, suivi de (Comp) si le fichier est compressé, (Brut) sinon"], ["Archive type", "BSA or BA2, followed by (Comp) if the file is compressed, (Raw) if not"])]) +
      h3(("Formats pris en charge", "Supported formats")) +
      table((["Archive", "Compression"], ["Archive", "Compression"]),
            [(["BSA 103 et 104", "zlib"], ["BSA 103 and 104", "zlib"]),
             (["BSA 105", "LZ4"], ["BSA 105", "LZ4"]),
             (["BA2 GNRL et DX10", "zlib ou LZ4 (Starfield)"], ["BA2 GNRL and DX10", "zlib or LZ4 (Starfield)"])]) +
      note(("Le tableau affiche au plus 2 500 fichiers. Le nombre indiqué en haut et l'extraction portent sur l'archive entière.",
            "The table shows up to 2,500 files. The count at the top and the extraction cover the whole archive.")),
      ("Archives", "Archives"))

# 3
d.opener("3", ("Extraire", "Extract"),
         ("Choisir la destination et suivre l'avancement.", "Choose the destination and follow the progress."),
         "extract.jpg", ("Extraction", "Extraction"))

d.add(title(("Extraction", "Extraction"), ("Extraire les fichiers", "Extracting the files")) +
      steps([("Cliquez sur <b>EXTRAIRE TOUT</b>.", "Click <b>EXTRACT ALL</b>."),
             ("Choisissez un dossier, ou créez-en un depuis la même fenêtre. Un dossier vide évite de remplacer des fichiers.",
              "Choose a folder, or create one from the same panel. An empty folder avoids replacing files."),
             ("Attendez le message de fin. Les dossiers de l'archive sont recréés dans la destination.",
              "Wait for the final message. The folders of the archive are recreated in the destination.")]) +
      shot("done", ("Extraction terminée.", "Extraction complete."), width="72%") +
      note(("Les fichiers de même nom sont remplacés sans question. Fermer la fenêtre ou quitter arrête l'extraction ; les fichiers déjà écrits restent en place.",
            "Files with the same name are replaced without asking. Closing the window or quitting stops the extraction; files already written stay in place.")),
      ("Extraction", "Extraction"))

d.add(title(("Extraction", "Extraction"), ("Textures et sécurité", "Textures and safety")) +
      text("Pour une archive BA2 de textures (DX10), mBAE reconstruit l'en-tête DDS de chaque texture.",
           "For a BA2 texture archive (DX10), mBAE rebuilds the DDS header of each texture.", tags=True) +
      text("Un fichier dont le chemin interne est absolu ou contient « .. » n'est pas extrait : il aurait pu s'écrire hors du dossier choisi. Le message final compte ces fichiers ignorés. Les fichiers tronqués sont comptés à part, comme illisibles.",
           "A file whose internal path is absolute or contains “..” is not extracted, because it could be written outside the chosen folder. The final message counts these skipped files. Truncated files are counted separately, as unreadable.") +
      h3(("Les messages", "Messages")) +
      table((["Message", "Signification"], ["Message", "Meaning"]),
            [(["En attente", "Aucune archive ouverte"], ["Waiting", "No archive open"]),
             (["Prêt pour l'extraction.", "L'archive est lue"], ["Ready to extract.", "The archive has been read"]),
             (["Extraction terminée", "Fichiers extraits ; les ignorés et les illisibles sont comptés"], ["Extraction complete", "Files extracted; skipped and unreadable ones are counted"]),
             (["Archive vide.", "Rien à extraire"], ["Empty archive.", "Nothing to extract"]),
             (["Archive non reconnue", "Ce n'est ni un .bsa ni un .ba2 valide"], ["Unrecognized archive", "Not a valid .bsa or .ba2"]),
             (["Archive corrompue", "Table ou données tronquées. Retéléchargez le fichier"], ["Corrupted archive", "Truncated table or data. Download the file again"]),
             (["Décompression impossible", "Des données de l'archive sont invalides"], ["Cannot decompress", "Some data in the archive is invalid"]),
             (["Impossible de lire l'archive", "Le fichier ne peut pas être ouvert ou un fichier ne peut pas être écrit ; le détail suit"], ["Cannot read the archive", "The archive cannot be opened or a file cannot be written; details follow"])]),
      ("Extraction", "Extraction"))

# 4
d.chapter("4", ("Menus, langue, mises à jour", "Menus, language, updates"))
d.add(title(("Réglages", "Settings"), ("Menus et mises à jour", "Menus and updates")) +
      table((["Menu", "Commandes"], ["Menu", "Commands"]),
            [(["mBAE", "À propos, Rechercher les mises à jour…, Masquer (<kbd>⌘H</kbd>), Quitter (<kbd>⌘Q</kbd>)"], ["mBAE", "About, Check for Updates…, Hide (<kbd>⌘H</kbd>), Quit (<kbd>⌘Q</kbd>)"]),
             (["Édition", "Copier (<kbd>⌘C</kbd>), Tout sélectionner (<kbd>⌘A</kbd>)"], ["Edit", "Copy (<kbd>⌘C</kbd>), Select All (<kbd>⌘A</kbd>)"]),
             (["Langue", "Automatique (système), Français, English, Español, Italiano"], ["Language", "Automatic (system), Français, English, Español, Italiano"]),
             (["Fenêtre", "Réduire (<kbd>⌘M</kbd>)"], ["Window", "Minimize (<kbd>⌘M</kbd>)"])]) +
      h3(("Mises à jour", "Updates")) +
      bullets([("mBAE cherche une nouvelle version sur GitHub au plus une fois par jour.", "mBAE looks for a new release on GitHub at most once a day."),
               ("La fenêtre propose « Installer et relancer », « Plus tard » ou « Ignorer cette version ».", "The window offers “Install and relaunch”, “Later” or “Skip this version”."),
               ("La signature de la nouvelle version est vérifiée avant l'installation.", "The signature of the new version is verified before it is installed.")]) +
      note(("Le choix de langue est enregistré dans <code>~/Library/Application Support/mBAE/config.json</code>.",
            "Your language choice is saved in <code>~/Library/Application Support/mBAE/config.json</code>.")),
      ("Réglages", "Settings"))

d.chapter("5", ("Questions et soutien", "Questions and support"))
d.add(title(("Aide", "Help"), ("Questions fréquentes", "Frequently asked questions")) +
      h3(("Puis-je créer ou modifier une archive ?", "Can I create or edit an archive?")) +
      text("Non. mBAE lit et extrait seulement.", "No. mBAE only reads and extracts.") +
      h3(("Puis-je extraire un seul fichier ?", "Can I extract a single file?")) +
      text("Non. Extrayez l'archive dans un dossier vide, puis prenez le fichier voulu.", "No. Extract the archive into an empty folder, then take the file you need.") +
      h3(("Mon archive d'origine risque-t-elle quelque chose ?", "Is my original archive at risk?")) +
      text("mBAE l'ouvre en lecture seule. Évitez seulement d'extraire par-dessus des fichiers que vous voulez garder.", "mBAE opens it read-only. Just avoid extracting over files you want to keep.") +
      note(("Aide et communauté : Discord du Skyrim Mac Toolkit, discord.gg/jRS4rvynx6. Bugs : GitHub Issues. Licence MIT, fourni en l'état et sans garantie.",
            "Help and community: Skyrim Mac Toolkit Discord, discord.gg/jRS4rvynx6. Bugs: GitHub Issues. MIT license, provided as is and without warranty.")) +
      identity("mBAE fait partie du SKYRIM MAC TOOLKIT.", "mBAE is part of the SKYRIM MAC TOOLKIT."),
      ("Aide", "Help"))
