# Adding a template

1. Make a folder in `templates/`, named with `a-z`, `0-9` and `-`.
2. Add `template.json`, `canvas.json`, your CSV files and, if you like, a `README.md`. The [format](https://sql.garden/cli/template) is in the app's docs.
3. Check it: `scripts/check.sh`, with [`sqlgarden`](https://sql.garden/cli/) 0.5.0 or later.
4. Open a pull request.

## What we ask

- Name a license in `template.json` that lets others use and change the template. CC0-1.0 and CC-BY-4.0 are good choices.
- Only include data you're allowed to share. No personal information about real people.
- Keep the folder under 5 MB.
- Say in the description what the template does, plainly.

A maintainer reads every query before merging.
