# Voxel Max translations

The words in [Voxel Max](https://voxelmax.com), the voxel art and animation app for iPhone, iPad and Mac, in every language it speaks. Anyone can propose a better translation or a new language here, and reviewed changes ship with the next release of the app.

## What is here

| Folder | Contents |
| --- | --- |
| `languages/` | One XLIFF file per language, with every string the app shows: menus, buttons, tooltips, alerts, VoiceOver labels and Settings. |
| `glossary/` | The terms the app uses again and again, and their agreed translation in each language. |
| `style/` | A short style guide per language: how to address the reader, buttons and menu items, punctuation, plurals. |
| `context/` | Screenshots of the app's main screens in each language on iPhone and iPad, at the largest text size, so you can see where a string appears and how much room it has. |
| `tools/check.py` | The checks every change must pass. |
| `tools/sync.sh` | For maintainers: export the app's catalogs to these files, and import a merged contribution back into the app. |

## Languages

| Language | File | Status |
| --- | --- | --- |
| Japanese | `languages/ja.xliff` | Reviewed by Claude; native-speaker review welcome |
| Chinese, Simplified | `languages/zh-Hans.xliff` | Reviewed by Claude; native-speaker review welcome |
| Korean | `languages/ko.xliff` | Reviewed by Claude; native-speaker review welcome |
| German | `languages/de.xliff` | Reviewed by Claude; native-speaker review welcome |
| French | `languages/fr.xliff` | Reviewed by Claude; native-speaker review welcome |
| Spanish | `languages/es.xliff` | Reviewed by Claude; native-speaker review welcome |
| Italian | `languages/it.xliff` | Reviewed by Claude; native-speaker review welcome |
| Portuguese, Brazil | `languages/pt-BR.xliff` | Reviewed by Claude; native-speaker review welcome |
| Romanian | `languages/ro.xliff` | Reviewed by Claude; native-speaker review welcome |

Every translation was written and reviewed by Claude, an AI model, against Apple's own wording in each language. None has been reviewed by a native speaker yet, and that review is the most useful contribution you can make.

Each string carries a `state`:
- `translated`: reviewed by Claude;
- `signed-off`: reviewed by a native speaker;
- `needs-review-translation`: changed and waiting for review;
- `new`: no translation yet. A few Siri phrases are `new` on purpose: they are optional extra ways to say a command, and a language may need fewer of them than English.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). In short: edit the `<target>` of the string in your language's file, run `python3 tools/check.py`, and open a pull request.

## For maintainers

The XLIFF files are generated from the app's String Catalogs. These cover the app, the action descriptions, the storyboards, the Siri phrases, InfoPlist, both extensions and Settings. The tool that reads and writes them lives in the app repository (`scripts/l10n/`), so the commands below take the path of an app checkout.

- Export the app's catalogs to `languages/`, copy the glossaries and style guides, and run the checks:
  `tools/sync.sh export ~/path/to/voxelmax`
- After merging a contribution here, import it into the app. The tool rejects unknown strings and any target that fails the placeholder, plural, markup, brand-name or ellipsis checks, and changes nothing if one fails:
  `tools/sync.sh import ~/path/to/voxelmax languages/de.xliff`
  The imported strings stay marked as waiting for review. Add `--check` to only report, or `--signed-off` once a native speaker has approved the change.

## Licence

The translations, glossaries, style guides and English source strings in this repository are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may share and adapt them for any purpose, including commercially, as long as you give credit.

Attribution: "Voxel Max translations by ndreca FZE and the Voxel Max translation contributors, CC BY 4.0, https://github.com/ndreca/voxelmax-translations".

Every commit carries a Developer Certificate of Origin sign-off; see [CONTRIBUTING.md](CONTRIBUTING.md#sign-off-your-commits).
