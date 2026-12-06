# Contributing

Thank you for helping Voxel Max read well in your language.

## Fix a translation

1. Open `languages/<code>.xliff` and find the string. Search for the English text (`<source>`) or for the words you see in the app. The `<note>` under a string says where it appears.
2. Change the `<target>` text. Leave `<source>`, the `id` and everything else as it is, and set `state="needs-review-translation"` on the target you changed.
3. Run `python3 tools/check.py languages/<code>.xliff`. It must report 0 problems. Notes about length are hints: check the screenshots in `context/` to see how much room the text has.
4. Open a pull request. In its description, say in one line per string what was wrong.

You can also edit the files with any translation tool that reads XLIFF 1.2, such as Poedit, OmegaT or Xcode.

If you'd rather not use GitHub, write to contact@voxelmax.com with the screen, the current wording and your suggestion.

## Sign off your commits

Every commit must be signed off. Commit with `git commit -s`, which adds a line such as:

```
Signed-off-by: Your Name <you@example.com>
```

The name and email must match the commit's author. By signing off you agree to the [Developer Certificate of Origin 1.1](https://developercertificate.org): you wrote the change, or have the right to submit it, and you agree it is published under this repository's licence, [CC BY 4.0](LICENSE).

Why: these translations ship inside Voxel Max. The sign-off is a short, public record that each contribution may be shipped and shared under CC BY 4.0, without a separate agreement to sign. Contributors are credited in the app's Acknowledgements.

A pull request check fails if any commit lacks a matching sign-off. To fix your last commit: `git commit --amend -s --no-edit`. To fix several: `git rebase --signoff main`, then push again with `git push --force-with-lease`.

## Rules every translation follows

- Keep placeholders exactly: `%@`, `%lld`, `%1$@` and so on. You may reorder them with numbered forms (`%1$@`, `%2$@`).
- Keep markup such as `<bold>…</bold>`, line breaks, and leading or trailing spaces.
- End with the ellipsis character `…` when the English does. Never use three dots.
- Keep these names as they are: Voxel Max, Foundry, MagicaVoxel, Qubicle, VoxEdit, Blockbench, iCloud, Apple Pencil, and the formats VMAX, VOX, QB, GLTF, GLB, OBJ, FBX, STL, USDZ, DAE, SCNZ, PNG and MP4.
- Use Apple's own wording for your language wherever the system has a term (Undo, Share, Export, Settings and so on), and the terms in `glossary/<code>.md`.
- Follow `style/<code>.md` for the form of address, capitalisation and punctuation.
- Keep buttons, menu items and tab titles short. Text that does not fit is cut off with an ellipsis, which we don't ship.
- Plural strings have one entry per plural form of your language (`|==|plural.one`, `plural.few`, `plural.other`). Each must read correctly for the numbers it covers.

## How reviews work

1. `tools/check.py` runs on every pull request and must pass.
2. A second speaker of the language reviews the change. Reviewers comment on the pull request; the author answers or updates it.
3. A maintainer merges it once it is approved, and marks the strings `translated`.
4. The change reaches the app with the next release, after a check that no screen cuts it off.

## Add a language

1. Open an issue named after the language and its code (for example `Polish (pl)`).
2. First pull request: `glossary/<code>.md` and `style/<code>.md`, following the existing ones. A reviewer who speaks the language approves them before the full translation starts.
3. Second pull request: `languages/<code>.xliff`. A maintainer creates the file with every string for you to fill in.
4. Before the language ships, every screen is checked on iPhone, iPad and Mac so no text is cut off.

## What we can't accept

- Changes to the English text. If the English is wrong or unclear, open an issue.
- Machine translation pasted in without review. Machine drafts are fine as a starting point if you read and correct every string.
