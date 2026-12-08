# Livestock glossary

The shared glossary of terms and acronyms for Defra's Livestock Information Transformation Programme (LITP) and the Livestock Reporting Service (LRS).

- **Source:** `glossary.md` in this repository. This is the only place to edit it.
- **Published view:** the Confluence page "Livestock Glossary" (LDD space, page ID 6655411854). It is overwritten on every publish, so **don't edit the Confluence page directly**, because your changes will be lost.

## Suggesting a change

If you don't edit this repo, use the **Suggest a change** link at the top of the glossary. It opens a GitHub issue that asks for the term, the type of change, the suggested wording and the source. Please don't include personal details.

## Adding or changing an entry

Each entry is one line in this format:

```
- **Term**: Description.
```

- Write the entry as plain text. Don't add the `<a name="…">` anchor, the links or the letter heading yourself. The script adds them.
- You can add a new entry anywhere, even at the bottom. The script sorts it into its letter section.
- For a term with several names, separate them with ` / `, for example `**CTSO / CTS Online**`. Each name is linked wherever it appears in other entries.
- Add **(?)** to a term, for example `**RAS (?)**`, when its expansion or meaning is inferred or unconfirmed.
- Keep each entry on a single line. The script stops if it finds a line that isn't an entry, a heading or blank.
- Commit to `main`. The workflows below do the rest.

## What the automation does

| Part | What it does |
|---|---|
| `scripts/link_terms.py` | Merges all entries into one A to Z list under `### A`, `### B` and so on. Adds the letter bar, an anchor for each entry, a "Back to top" link after each section, and the "Last updated · Suggest a change" line. Links the first mention, in each description, of any term that has its own entry. It never changes wording, and running it twice gives the same result. |
| `scripts/publish_confluence.py` | Converts `glossary.md` with md2cf, then turns the anchors and in-page links into Confluence's own anchor macros and anchor links, so they work in Confluence. Updates the existing page. |
| `.github/workflows/link-glossary.yml` | Runs whenever `glossary.md` or the script changes, on any branch. It runs `link_terms.py` and commits the result back to the same branch. |
| `.github/workflows/publish-confluence.yml` | Runs on pushes to `main` that change `glossary.md` or `scripts/`. It runs `link_terms.py`, then `publish_confluence.py`. You can also run it by hand from the Actions tab. |
| `.github/ISSUE_TEMPLATE/glossary-change.md` | The form behind "Suggest a change". |

Some words are deliberately left unlinked because they appear almost everywhere: "Animal", "Application" and "Owner". To change that, edit `NO_LINK_ALIASES` in `link_terms.py`.

To run the script locally (Python 3):

```
python scripts/link_terms.py glossary.md           # sort and link in place
python scripts/link_terms.py glossary.md --check   # report only
pip install md2cf==2.3.0
python scripts/publish_confluence.py glossary.md --dry-run   # show Confluence output without publishing
```

## Secrets

Set these under **Settings → Secrets and variables → Actions**. Never commit their values.

| Secret | What it holds |
|---|---|
| `CONFLUENCE_HOST` | The Confluence REST API address, ending in `/wiki/rest/api` |
| `CONFLUENCE_USERNAME` | The email address of the account that publishes |
| `CONFLUENCE_PASSWORD` | An API token for that account (not its password) |

`CONFLUENCE_PAGE_ID` (6655411854) is set in `publish-confluence.yml`.

## Troubleshooting

| Error in the Actions log | Cause and fix |
|---|---|
| `can't open file '.../scripts/link_terms.py'` (or `publish_confluence.py`) | The script isn't at that path. Check that it's in a `scripts/` folder at the root of the repo, with that exact name. |
| `Two entries give the same anchor` or `These entries share a name but have different text` | Two entries have the same term. This often happens after a paste leaves old lines behind. Exact repeats are now removed automatically. For the rest, the log lists each pair with its line numbers: keep one, or rename one. |
| `Line N is not an entry, a heading or blank` | A line has the wrong format, for example a description that runs onto a second line or a stray note. Fix that line. |
| `Missing settings: CONFLUENCE_…` | A secret isn't set, or its name doesn't match the workflow. Check the names in the Secrets table above. |
| `403 Forbidden` (or `401`) from Confluence | Confluence refused the account. Check that the API token is current, that the username is the email address that owns the token, and that the account can edit the page. A wrong `CONFLUENCE_HOST` can also cause this. |
| Links show in Confluence but don't jump | The page was published with plain md2cf instead of `publish_confluence.py`. Make sure the publish workflow is `publish-confluence.yml`. |
| The link workflow fails when it pushes | Branch protection on `main` may be blocking pushes from GitHub Actions. Allow them, or edit on a branch and merge. |
