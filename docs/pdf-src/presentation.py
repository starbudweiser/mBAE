"""mBAE, document « Présentation » (FR | EN)."""
from socle_pdf import *

d = Doc("presentation", ("Présentation", "Overview"), "cover-presentation.jpg")
d.cover(("Ouvrir et extraire les archives .bsa et .ba2 de Bethesda sur Mac.",
         "Open and extract Bethesda .bsa and .ba2 archives on a Mac."))
d.toc()

# 1
d.opener("1", ("Pourquoi mBAE", "Why mBAE"),
         ("Skyrim, Fallout 4 et Starfield rangent leurs fichiers dans des archives. mBAE montre ce qu'elles contiennent et les extrait, directement sous macOS.",
          "Skyrim, Fallout 4 and Starfield keep their files in archives. mBAE shows what is inside and extracts them, directly on macOS."),
         "why.jpg", ("Présentation", "Overview"))

d.add(title(("Présentation", "Overview"), ("Ce que fait l'appli", "What the app does")) +
      cards([("Deux formats", "Les archives BSA (versions 103, 104 et 105) et les archives BA2 générales (GNRL) ou de textures (DX10).",
              "Two formats", "BSA archives (versions 103, 104 and 105) and BA2 archives, general (GNRL) or texture (DX10)."),
             ("La liste des fichiers", "Chemin, taille et type de chaque fichier, avec des colonnes triables, avant d'écrire quoi que ce soit.",
              "The file list", "Path, size and type of every file, in sortable columns, before anything is written."),
             ("L'extraction complète", "Un bouton extrait toute l'archive dans le dossier choisi et conserve l'arborescence. La compression zlib ou LZ4 est gérée.",
              "Full extraction", "One button extracts the whole archive into the folder you choose and keeps the folder tree. zlib and LZ4 compression are handled."),
             ("Une appli Mac", "Écrite en Swift, signée et notarisée par Apple. Ni Python, ni Wine, ni machine virtuelle.",
              "A Mac app", "Written in Swift, signed and notarized by Apple. No Python, no Wine, no virtual machine.")]) +
      shot("archive", ("Une archive de démonstration ouverte dans mBAE.", "A demo archive open in mBAE."), width="72%"),
      ("Présentation", "Overview"))

# 2
d.opener("2", ("Comment ça marche", "How it works"),
         ("Déposer une archive, vérifier son contenu, choisir un dossier.",
          "Drop an archive, check its content, choose a folder."),
         "how.jpg", ("Fonctionnement", "How it works"), right=True)

d.add(title(("Fonctionnement", "How it works"), ("En trois étapes", "In three steps")) +
      steps([("<b>Ouvrir une archive</b> : glissez-la sur la fenêtre ou cliquez sur « Ouvrir une archive (.bsa / .ba2) ».",
              "<b>Open an archive</b>: drag it onto the window or click “Open an archive (.bsa / .ba2)”."),
             ("<b>Parcourir la liste</b> et trier par chemin, taille ou type.",
              "<b>Browse the list</b> and sort by path, size or type."),
             ("<b>Cliquer sur « EXTRAIRE TOUT »</b> et choisir le dossier de destination.",
              "<b>Click “EXTRACT ALL”</b> and choose the destination folder.")]) +
      shot("done", ("La fin d'une extraction : la barre est pleine et le nombre de fichiers s'affiche.",
                    "The end of an extraction: the bar is full and the file count is shown."), width="78%"),
      ("Fonctionnement", "How it works"))

# 3
d.chapter("3", ("En bref", "At a glance"))
d.add(title(("En bref", "At a glance"), ("Fiche technique et limites", "Facts and limits")) +
      table((["Sujet", "Détail"], ["Topic", "Detail"]),
            [(["Système", "macOS 15 Sequoia ou plus, Apple Silicon"], ["System", "macOS 15 Sequoia or later, Apple Silicon"]),
             (["Formats lus", "BSA 103, 104, 105 · BA2 GNRL et DX10"], ["Formats read", "BSA 103, 104, 105 · BA2 GNRL and DX10"]),
             (["Langues", "français, anglais, espagnol, italien"], ["Languages", "French, English, Spanish, Italian"]),
             (["Apparence", "sombre"], ["Appearance", "dark"]),
             (["Mises à jour", "recherche quotidienne sur GitHub, signature vérifiée"], ["Updates", "daily check on GitHub, signature verified"])]) +
      h3(("À savoir avant de commencer", "Before you start")) +
      bullets([("mBAE lit et extrait. Il ne crée pas d'archive et ne modifie jamais celle que vous ouvrez.", "mBAE reads and extracts. It does not create archives and never changes the one you open."),
               ("L'extraction porte sur toute l'archive, sans choix fichier par fichier.", "Extraction covers the whole archive, with no file-by-file selection."),
               ("Un fichier de même nom déjà présent dans la destination est remplacé sans question.", "A file with the same name already in the destination is replaced without asking."),
               ("Le tableau affiche au plus 2 500 fichiers. L'extraction les traite tous.", "The table shows up to 2,500 files. Extraction processes all of them.")]),
      ("En bref", "At a glance"))

d.chapter("4", ("Licence et soutien", "License and support"))
d.add(title(("Licence et soutien", "License and support"), ("Libre et gratuit", "Free and open source")) +
      identity("mBAE fait partie du SKYRIM MAC TOOLKIT.", "mBAE is part of the SKYRIM MAC TOOLKIT.") +
      text(["mBAE est publié sous <b>licence MIT</b>, en l'état et sans garantie. Le code source est sur <b>github.com/starbudweiser/mBAE</b>.",
            "Skyrim, Fallout et Starfield appartiennent à leurs ayants droit."],
           ["mBAE is released under the <b>MIT license</b>, as is and without warranty. The source code is at <b>github.com/starbudweiser/mBAE</b>.",
            "Skyrim, Fallout and Starfield belong to their respective owners."], tags=True) +
      note(("Aide et communauté : Discord du Skyrim Mac Toolkit, discord.gg/jRS4rvynx6. Bugs : GitHub Issues.",
            "Help and community: Skyrim Mac Toolkit Discord, discord.gg/jRS4rvynx6. Bugs: GitHub Issues.")) +
      stats([("2", ("familles d'archives", "archive families")), ("4", ("langues", "languages")), ("2.0.2", ("version décrite ici", "version described here"))]),
      ("Licence", "License"))
