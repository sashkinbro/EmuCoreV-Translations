# EmuCoreV Translations

The catalogue of fan translations of PS Vita games that [EmuCoreV](https://github.com/sashkinbro/EmuCoreV) shows in **Translations**. The app reads [`catalog.json`](catalog.json) from here, so a new translation appears in it without an update of the app.

[Українською](#українською)

## What is in it

Every entry names a game, its title IDs, the language, the authors and **their own page**. The translations belong to their authors. This repository holds links, not files: a package is put here for installation with one press only when its authors agree to that.

If you are an author and want an entry corrected, removed or turned into a one-press installation, open an [issue](https://github.com/sashkinbro/EmuCoreV-Translations/issues).

The Ukrainian entries come from [PS Vita UA Hub](https://psvita.uagamehub.com/), the first list of English ones from [GameBrew](https://www.gamebrew.org/wiki/Category:Vita_game_translations). Thank you!

## Installing a translation in EmuCoreV

1. Hold a game in the library and choose **Translations**, or open **Translations** in the menu of the app.
2. Press **Install** when the entry has it. Otherwise open the author's page, download the archive there and choose **From a file**.
3. Start the game anew.

An archive (ZIP, 7z, RAR) or a folder is recognised in the shapes authors use: `rePatch/<title ID>/…`, `<title ID>/…`, `app/…`, `patch/…`, `reAddcont/<title ID>/…`, or just the files as they lie in the game. The files of the game are never changed: switch the translation off and the game is as before.

## Adding an entry

Add an object to `translations` in `catalog.json` and open a pull request, or open an issue with the same facts.

```json
{
  "id": "titan-souls-uk",
  "game": "Titan Souls",
  "language": "uk",
  "titles": [{ "id": "PCSB00720", "version": "01.01" }],
  "version": "1.0.0",
  "authors": "Who made it",
  "page": "https://the.page/of/the/authors",
  "source": "Where the entry comes from",
  "content": ["text", "images"],
  "notes": { "en": "Set the system language to English.", "uk": "Мова системи: English." },
  "file": { "url": "https://…/titan-souls-uk.zip", "size": 123456, "sha256": "…" }
}
```

| Field | |
|---|---|
| `id` | Letters, digits, `-` and `_`; never changes, the app knows an installed translation by it |
| `game` | The title of the game in English |
| `language` | A language tag: `uk`, `ru`, `en`, `fr`, `pt-BR`, `zh-Hans`… |
| `titles` | Every release the translation is made for; `version` only when it needs that update of the game |
| `version` | The version of the translation; a new one is offered as an update |
| `authors`, `page` | Who made it and where they published it; `https` only |
| `source` | Optional: the list the entry was taken from |
| `content` | `text`, `images`, `voice`; `partial` when not everything is translated |
| `notes` | Optional: what the player has to know, by language; English is the fallback |
| `file` | Optional, **only with the consent of the authors**: a ZIP with `rePatch/<title ID>/…`, its size and SHA-256 |

Not accepted: files of games, links to pirated games, translations of games for adults only.

`python tools/check.py` checks the file.

## Українською

Каталог фанатських перекладів ігор PS Vita для [EmuCoreV](https://github.com/sashkinbro/EmuCoreV). Додаток читає звідси [`catalog.json`](catalog.json), тож новий переклад з'являється в ньому без оновлення додатку.

**Переклади належать їхнім авторам.** Тут лежать посилання на сторінки авторів, а не файли. Пакет для встановлення однією кнопкою додаємо лише зі згоди авторів. Якщо ви автор і хочете виправити запис, прибрати його чи дати встановлення однією кнопкою, відкрийте [issue](https://github.com/sashkinbro/EmuCoreV-Translations/issues).

Українські записи взято з [PS Vita UA Hub](https://psvita.uagamehub.com/), перший список англійських з [GameBrew](https://www.gamebrew.org/wiki/Category:Vita_game_translations). Дякуємо!

**Як встановити:** затисніть гру в бібліотеці й виберіть «Переклади». Якщо в записі є «Встановити», натисніть. Якщо ні, відкрийте сторінку автора, завантажте архів і виберіть «З файлу». Файли самої гри не змінюються, переклад можна будь-коли вимкнути.

**Як додати переклад:** допишіть запис у `catalog.json` (поля описані в таблиці вище) і відкрийте pull request, або напишіть те саме в issue.
