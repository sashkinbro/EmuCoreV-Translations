# EmuCoreV Translations

Fan translations of PS Vita games, all in one list. Every language, every translation we can find.

[EmuCoreV](https://github.com/sashkinbro/EmuCoreV) shows this list in **Translations**. New entries appear in the app on their own, no update needed.

**In the list now:** English, Chinese, Russian, Spanish, Ukrainian, Vietnamese, French, Korean, Turkish, Portuguese, Italian.

## How to install

1. Hold a game in the library and choose **Translations**.
2. Found one? Press **Install**, or open its page and download the archive.
3. Downloaded it yourself? Choose **From a file** (ZIP, 7z, RAR) or **From a folder**.
4. Start the game.

The game's own files stay as they are. Turn the translation off and the game is back to normal.

## Know one that is missing?

Open an [issue](https://github.com/sashkinbro/EmuCoreV-Translations/issues/new/choose) with a link, or add it to `catalog.json` and send a pull request:

```json
{
  "id": "titan-souls-uk",
  "game": "Titan Souls",
  "language": "uk",
  "titles": [{ "id": "PCSB00720", "version": "01.01" }],
  "version": "1.0.0",
  "authors": "Who made it",
  "page": "https://page-of-the-translation",
  "content": ["text", "images"],
  "notes": { "en": "Set the system language to English." }
}
```

- `id`: any unique name, it never changes
- `language`: `en`, `fr`, `uk`, `pt-BR`, `zh-Hans`…
- `titles`: game IDs, and the game version if it matters
- `content`: `text`, `images`, `voice`, and `partial` if it is not finished
- `notes`: optional, what the player should know
- `file`: optional, for the **Install** button: `{ "url": "…", "size": 123, "sha256": "…" }`, a ZIP with `rePatch/<game ID>/…`

Check the file with `python tools/check.py`.

## Authors

All credit goes to the people who made these translations. The list links to their pages; the **Install** button is added when the author is fine with it. Want something changed or removed? Open an issue.

Thanks to [PS Vita UA Hub](https://psvita.uagamehub.com/), [GameBrew](https://www.gamebrew.org/wiki/Category:Vita_game_translations) and [VNDB](https://vndb.org/).
