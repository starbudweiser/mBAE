# mBAE: user guide

Version 2.0.2 · macOS 15 Sequoia or later (Apple Silicon) · SKYRIM MAC TOOLKIT

mBAE opens Bethesda archives (Skyrim .bsa, Fallout 4 and Starfield .ba2), lists their content and extracts them into a folder. It reads archives without changing them and does not create any.

## Installation

1. Download the zip from Nexus Mods or from the [GitHub releases](https://github.com/starbudweiser/mBAE/releases/latest), then unzip it.
2. Move `mBAE.app` to your Applications folder.

If the old `BAE.app` is still installed, remove it: macOS treats mBAE as a different app. The app is signed and notarized by Apple.

## The window

![mBAE window with a demo archive](img/archive-en.png)

At the top, the open button, then the archive name, its format and the file count. In the middle, the list. At the bottom, the progress bar, the status message and the `EXTRACT ALL` button.

## Opening an archive

Drag a .bsa or .ba2 file anywhere onto the window, or click `Open an archive (.bsa / .ba2)`.

| Column | Content |
| --- | --- |
| File path | Where the file sits inside the archive |
| Raw size | In KB. For a BSA, the space taken inside the archive; for a BA2, the unpacked size |
| Archive type | BSA or BA2, with (Comp) for a compressed file and (Raw) otherwise |

Click a column title to sort the list. It shows up to 2,500 files, but the count and the extraction cover the whole archive.

| Archive | Compression |
| --- | --- |
| BSA 103 and 104 | zlib |
| BSA 105 | LZ4 |
| BA2 GNRL and DX10 | zlib or LZ4 (Starfield) |

## Extracting

1. Click `EXTRACT ALL`.
2. Choose a folder or create one.
3. Wait for the final message.

![Extraction complete](img/done-en.png)

The folder tree of the archive is recreated in the destination. Files with the same name are replaced without asking, so an empty folder is the safest choice. Closing the window or quitting stops the extraction, and files already written stay in place.

For BA2 textures (DX10), mBAE rebuilds the DDS header. Files whose internal path is absolute or contains `..` are not extracted; the final message counts them. Files whose data is truncated are not written either: the message reports them separately, as unreadable.

You cannot extract a single file: extract everything, then take the one you need.

## Messages

| Message | Meaning |
| --- | --- |
| Waiting | No archive open |
| Ready to extract. | The archive has been read |
| Extraction complete | Files extracted, and skipped if any |
| Extraction complete, with unreadable files | Truncated data: those files are not written; download the archive again |
| Empty archive. | Nothing to extract |
| Unrecognized archive | Not a valid .bsa or .ba2 |
| Corrupted archive | Truncated table or data; download the file again |
| Cannot decompress | Invalid data in the archive |
| Cannot read the archive | Opening or writing failed; details follow |

## Language and updates

The interface is available in English, French, Spanish and Italian. It follows your Mac's language, with English as the fallback. Use the `Language` menu to change it.

mBAE looks for a new release on GitHub at most once a day. The window offers `Install and relaunch`, `Later` or `Skip this version`, and the signature is verified before installing. `Check for Updates…` in the mBAE menu runs the check on demand.

## Help and license

Help on the [Skyrim Mac Toolkit Discord](https://discord.gg/jRS4rvynx6), bugs on [GitHub Issues](https://github.com/starbudweiser/mBAE/issues). MIT license, provided as is and without warranty.
