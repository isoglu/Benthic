<p align="center">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/hero-night.svg"><img src="docs/hero.svg" alt="A yellow submarine shines its light on a real paper: verified. Further on, an anglerfish holds out a paper that looks just right: not found, probably invented." width="100%"></picture>
</p>

<p align="center"><strong>Checks reference lists from AI chats for invented, wrong and retracted sources, and fetches the real papers.</strong></p>

<p align="center">
Language models cite dozens of sources in seconds. Some are invented, some were retracted, and nearly all still have to be found.<br>
Paste the list, and Benthic checks every source and downloads the real ones from open access.
</p>

<p align="center">
  <a href="https://github.com/isoglu/benthic/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/isoglu/benthic?label=release&color=0f6cd8"></a>
  <a href="https://github.com/isoglu/benthic"><img alt="GitHub stars" src="https://img.shields.io/github/stars/isoglu/benthic?style=flat&logo=github&label=stars&color=0f6cd8"></a>
  <a href="https://github.com/isoglu/benthic/actions/workflows/tests.yml"><img alt="Tests" src="https://github.com/isoglu/benthic/actions/workflows/tests.yml/badge.svg?branch=main"></a>
  <a href="LICENSE"><img alt="License: AGPL-3.0" src="https://img.shields.io/badge/license-AGPL--3.0-0f6cd8"></a>
  <img alt="macOS 13 or later" src="https://img.shields.io/badge/macOS-13%2B-0f6cd8?logo=apple&logoColor=white">
  <img alt="Python 3.12" src="https://img.shields.io/badge/python-3.12-0f6cd8?logo=python&logoColor=white">
  <a href="#connect-your-ai-assistant-mcp"><img alt="MCP server with 26 tools" src="https://img.shields.io/badge/MCP-26%20tools-0f6cd8?logo=modelcontextprotocol&logoColor=white"></a>
  <img alt="Works with Zotero 7 and 8" src="https://img.shields.io/badge/Zotero-7%20%7C%208-0f6cd8?logo=zotero&logoColor=white">
  <a href="https://isoglu.com"><img alt="By Sinan Isoglu" src="https://img.shields.io/badge/by-Sinan%20Isoglu-8aa0ad"></a>
</p>

<p align="center">
  <a href="https://benthic.isoglu.com/download/"><img alt="Download for Mac" src="https://img.shields.io/badge/Download%20for%20Mac-0a84ff?style=for-the-badge&logo=apple&logoColor=white"></a>
</p>

<p align="center"><a href="https://benthic.isoglu.com/">Product page</a> · <a href="#how-it-works">How it works</a> · <a href="#features">Features</a> · <a href="#install">Install</a> · <a href="https://benthic.isoglu.com/roadmap/">Roadmap and ideas</a> · <a href="https://benthic.isoglu.com/blog/">Blog</a> · <a href="CHANGELOG.md">Changelog</a></p>

<p align="center">
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/check.png">
  <img src="docs/check.webp" alt="Six references from a chat answer get their verdicts one by one: two verified, one with its DOI corrected, one not found, one retracted and one whose DOI belongs to a different article" width="100%">
</picture>
</p>

The list can be an LLM answer, BibTeX, RIS, Markdown or plain DOIs. Benthic
runs as a native macOS app, as a local web interface and as a tool for Claude
and other AI clients (MCP). It is free and open source, for macOS 13 or later on
Apple Silicon and Intel, and also on [GitHub Releases](https://github.com/isoglu/benthic/releases/latest).

The interface is in English or German: the first launch asks, and Settings
switches it at any time. Everything runs locally on your Mac; Benthic only
talks to the scholarly services listed below.

## How it works

1. **Paste** a reading list or drop a whole thesis. Benthic finds every
   reference and identifier (DOI, arXiv, PMID) in it.
2. **Check.** Each reference is looked up in Crossref, OpenAlex and other
   registries, and gets one of seven verdicts (table below).
3. **Fetch.** For every real paper, Benthic first checks your own library,
   then eight open-access sources. If no open-access copy exists, it offers
   your university library's proxy link instead. During a run you can watch
   each source sink as deep as it has to (the live dive).

| Verdict | In German | Meaning |
|---|---|---|
| ✅ **Verified** | Bestätigt | The source exists and matches the citation |
| ✏️ **DOI corrected** | DOI korrigiert | The source exists; the given DOI was wrong or missing |
| ⚠️ **Deviates** | Weicht ab | The source exists, but year, title or authors differ |
| ❔ **Uncertain** | Unsicher | A similar match; please check yourself |
| 🔀 **Mismatch** | Passt nicht | The DOI belongs to a different work |
| ❌ **Not found** | Nicht auffindbar | No matching work found, probably invented |
| 🚫 **Retracted** | Zurückgezogen | The paper was retracted |

## Features

<table>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/verdicts-night.svg"><img src="docs/verdicts.svg" alt="A light passes over four references: verified, DOI corrected, not found, retracted" width="100%"></picture>
<h3>Every reference</h3>
<p>Does it exist, does it match the citation, is the DOI right, was it retracted?</p>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/thesis-night.svg"><img src="docs/thesis.svg" alt="A whale with the name thesis.pdf, and its references as small fish, each with a sign" width="100%"></picture>
<h3>Whole theses</h3>
<p>Drop a PDF, Word or LaTeX file: bibliography, citations, quotations and style in one go.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/dive-night.svg"><img src="docs/dive.svg" alt="Four papers sink on lines, each only as deep as it has to" width="100%"></picture>
<h3>The real papers</h3>
<p>Your own library first, then eight open-access sources, then your university's proxy link.</p>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/watch-night.svg"><img src="docs/watch.svg" alt="A sonar with green dots, one of which turns red" width="100%"></picture>
<h3>Retraction watch</h3>
<p>Rechecks the sources in your projects once a day and tells you when one is retracted.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/assistant-night.svg"><img src="docs/assistant.svg" alt="An octopus is asked to check twelve sources and answers" width="100%"></picture>
<h3>Your AI assistant</h3>
<p>26 tools for Claude, ChatGPT with Codex, Gemini, Cursor and others.</p>
</td>
<td width="50%" valign="top">
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/private-night.svg"><img src="docs/private.svg" alt="A page lies in a clam like a pearl. A shark comes to look, and the clam is shut" width="100%"></picture>
<h3>Private</h3>
<p>No account, no telemetry, no server of its own. Your files stay on the Mac.</p>
</td>
</tr>
</table>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/verify-dark.png"><img src="docs/screenshots/verify.png" alt="Reference check report" width="100%"></picture>

Everything Benthic does, in four groups:

<details>
<summary><strong>🔎 Check a reading list</strong></summary>

- **Reference check (hallucination check).** Paste anything, Benthic finds the
  references and identifiers (DOI, arXiv, PMID) and checks each one: does it
  exist, does it match the citation (title, year, authors), is the DOI wrong or
  missing (Benthic finds the right one), and was the paper retracted.
- **What now?** Every flagged source says in plain words what to do about it,
  in the app and in the PDF report. For a reference that does not exist, Benthic
  suggests real papers closest to its title, as reading suggestions: cite only
  what you have read.
- **Web sources and grey literature.** Websites in the list are opened: a page
  that is reachable and carries the cited title counts as confirmed, a dead link
  gets its nearest copy in the Internet Archive. Book chapters and business or
  consulting sources, which the scholarly indexes rarely list, are marked
  uncertain with a note on where to check them.
- **Preprint to published version.** Confirmed arXiv, bioRxiv, SSRN and other
  preprints that have since appeared in a journal or proceedings are flagged,
  with the published reference to copy.
- **Questionable journals.** Journals that DOAJ removed for not adhering to best
  practice, or that falsely claim to be in DOAJ, are flagged in the list health
  (DOAJ lists, CC BY-SA 4.0 and CC0, loaded weekly). An optional check, off by
  default, recognises hijacked journal websites from the Retraction Watch
  Hijacked Journal Checker.
- **Signs of manipulation.** In a thesis, Benthic shows invisible characters
  inside words, letters from another script that look Latin (a Cyrillic "а"
  in "plagiarism"), text hidden in a Word file (hidden, white or tiny), and
  tortured phrases, the odd synonyms a paraphrasing tool leaves behind
  ("counterfeit consciousness" for artificial intelligence; list from Cabanac,
  Labbé and Magazinov 2021). Each finding shows where it is, to check in the
  file. White text in PDFs and text inside images are not detected.
- **Citation style.** Which style the list follows (APA 7, Harvard, Chicago,
  IEEE, Vancouver, DIN 1505), which entries break it and which fields are
  missing, with a correct version of each entry in the style you choose, or
  the whole corrected list in one go: every confirmed source rebuilt from the
  real data, with retracted and unconfirmed entries kept apart.
- **Reference list health.** For a project or a check report: are the sources
  real, how old are they (median age, age distribution, share from the last five
  years), where were they published (journal or preprint, citations per article
  from OpenAlex, the Finnish JUFO level, ranks from ranking lists you import
  yourself, such as VHB-JOURQUAL, ABDC, AJG or an SJR export) and how many PDFs
  you already have. Benthic ships no ranking lists; their publishers' terms apply.
- **PDF report.** One designed report per check, saved as a PDF: a cover, an
  overview with key figures and a source map, contents with page numbers, what
  to do for each group of flagged sources, then every source (verdicts,
  cross-check, quotations, published versions, style notes, key papers).

</details>

<details>
<summary><strong>🎓 Check a whole thesis</strong></summary>

- **Whole theses.** Drop a PDF or Word file. Benthic reads the bibliography,
  checks every entry and compares the list with the citations in the text: works
  cited but missing from the list, entries never cited, and citations whose year
  differs from the list (Smith 2019 in the text, Smith 2020 in the list).
- **LaTeX projects.** A `.tex` file with its `.bib` files (or the whole project
  as a `.zip` or folder): `\cite` keys missing from the `.bib`, `.bib` entries
  never cited, and every cited entry verified.
- **Quote check.** Every direct quotation in a thesis is looked up word for word
  in the downloaded full text of its source: found, wording differs (with the
  source's wording) or not found, and whether the cited page is right, also
  for journal page numbers.
- **Wording without quotation marks.** Every sentence of a thesis is compared
  with the downloaded full texts of the sources it cites: wording taken over
  verbatim, closely or in part without quotation marks, with the source passage
  next to it. Only the thesis's own sources are compared; this is not a
  plagiarism check against the web.
- **Find the passage.** For a confirmed source, Benthic searches the
  downloaded full text for the passages closest to the sentence that cites it,
  with page numbers. It ranks by wording; whether a passage supports the claim
  is for you (or your assistant) to judge as you read. When the sentence and the
  source are in different languages, the app translates the sentence on the Mac
  first (Apple Translation, macOS 15 or later). On Macs with Apple
  Intelligence (macOS 26), an on-device model adds a hint whether a passage
  supports the sentence; nothing leaves the Mac, and the judgement stays yours.
- **Watch a file.** Benthic rechecks a Word, PDF or LaTeX file whenever you
  save it, if its references or citations changed, and reports new problems.
- **Batch check for lecturers.** A folder of submissions (with subfolders,
  optional quotation checks and a project per batch), every file listed with
  its state and time remaining, totals, a problems filter, the problems of each
  file, a report per submission and a collective PDF report, export as CSV or
  Excel. Takes the "download all submissions" ZIP of a Moodle or ILIAS
  assignment as it is. For the course as a whole it shows how many submissions
  share each kind of problem, without names, and invented references that turn
  up in several submissions. The submissions stay on the Mac; only the
  references are looked up.

</details>

<details>
<summary><strong>📥 Find and fetch papers</strong></summary>

- **Find sources for a claim.** Type a statement and Benthic searches OpenAlex
  for real, unretracted papers with a DOI whose abstracts come closest to it,
  with the matching passage, open access only if you like. A statement in German
  is translated on the Mac first.
- **Key papers you may be missing.** Works that your confirmed sources cite
  again and again but that are not in your list (OpenAlex, or Crossref's open
  reference lists).
- **Open-access downloads.** Library first, then arXiv, OpenAlex, Unpaywall, Europe
  PMC, Semantic Scholar, CORE, publisher APIs (Elsevier with your own key) and
  Crossref. When a source lists a paper as free but gives no working PDF link,
  Benthic asks the publisher's page for its PDF, politely and only where its
  robots.txt allows. If a free copy is known but cannot be fetched automatically
  (for example behind a site's check for human visitors, which Benthic never
  works around), Benthic says why and links straight to the PDF. Otherwise, it offers your library proxy link (EZproxy
  or OpenAthens, or your library's OpenURL link resolver with `{doi}` in the
  address) and a polite request to the authors for a copy, with the publisher's
  page and their ORCID profiles.
- **Live dive.** During a run every source sinks as deep as it needs to, from
  the surface (your library) through the open-access sources.
- **Learning library.** A growing DOI index with import from Zotero (read from
  a copy, Zotero may stay open), BibTeX, RIS, Markdown or text. Known DOIs are
  skipped automatically.
- **Retraction watch.** Once a day Benthic rechecks every source in your
  projects (Crossref notices, including the Retraction Watch database, and
  OpenAlex) and tells you about retractions, expressions of concern and
  corrections.
- **Usage and limits.** Every request to every service is counted; Benthic
  keeps to their limits, waits through short pauses, skips a service whose daily
  allowance is used up, and never reports a source as missing because a
  database did not answer. Settings shows today's requests, what is left and a
  log without e-mail addresses or keys. Each report row shows which sources were
  asked and what they found.

</details>

<details>
<summary><strong>🧩 Work the way you do</strong></summary>

- **Projects.** Sources per research question with verdict and PDF status,
  "fetch missing" in one click, and bibliographies as BibTeX, RIS or formatted
  (APA, Harvard, Chicago, IEEE, DIN 1505). Share a project as a file with a
  supervisor or study group (sources and verdicts, no PDFs); they open it in
  their own Benthic, without an account.
- **Checks per project.** Check a project's sources again, run the retraction
  watch for one project, switch it off per project, and see each project's runs.
- **Overview.** Key figures, the funnel from "cited" to "in your library",
  where PDFs came from, verdicts and flagged sources, per project and period.
- **Zotero both ways.** Send confirmed sources to the collection open in Zotero
  (through Zotero's local connector) and check your whole Zotero library for
  retracted papers (read from a copy of its database; Zotero is never changed).
- **Zotero plug-in.** Select items in Zotero 7 or 8, right-click, **Check with
  Benthic**: each item gets a tag such as "Benthic: Verified" or "Benthic:
  Retracted". The plug-in talks only to the Benthic app on the same Mac.
- **Send from any app.** Select references anywhere and use Services › Check
  References with Benthic, the bookmarklet in your browser, or a
  `benthic://check?text=…` link.
- **MCP server.** Twenty-six tools for AI assistants: Claude Desktop, ChatGPT with
  Codex, Antigravity, Claude Code, Codex CLI, Gemini CLI, Grok Build, Cursor,
  LM Studio and VS Code. Most connect in one click from the settings, or with one
  command from the assistant itself. Runs an assistant starts appear live in the app.
- **Grimpo, a desk companion.** A small dumbo octopus that floats above all
  windows, outside the app. It takes a screenshot of an area and reads its text
  and DOIs on the Mac, keeps links, text and the open browser tab as finds, and
  walks you through a paper in nine steps, from topic to submission, with a
  checklist per project. Its right-click menu hides it; it comes back under
  Window or in the settings.
- **Native macOS app.** Swift and WKWebView, universal for Apple Silicon and
  Intel (macOS 13 or later), with the Python backend bundled: no Python needed
  on the target Mac. Command palette (`⌘K`), dark mode, notifications, export
  to CSV and XLSX, history of the last 50 runs, updates in one click.

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/screenshots/overview-dark.png"><img src="docs/screenshots/overview.png" alt="Overview: from LLM suggestion to library" width="100%"></picture>

| Whole thesis: cross-check and citation style | The passage behind a citation |
|---|---|
| ![Cross-check of a seminar paper](docs/screenshots/thesis.png) | ![Passages that match a cited sentence](docs/screenshots/passage.png) |

| Retraction watch | Download results (dark mode) |
|---|---|
| ![Retraction watch over project sources](docs/screenshots/watch.png) | ![Download results](docs/screenshots/results-dark.png) |

![Batch check of a folder of submissions](docs/screenshots/batch.png)

## Install

Download the latest Benthic for macOS from the
[download page](https://benthic.isoglu.com/download/) or from
[GitHub Releases](https://github.com/isoglu/benthic/releases/latest): one disk image
for Apple Silicon and Intel, macOS 13 or later. Open it and drag Benthic into
Applications. Versions for Windows and Linux are planned.

Benthic is free and not notarised by Apple, because notarisation needs a paid
Apple Developer account. macOS therefore blocks the first launch: open
**System Settings → Privacy & Security**, scroll down to the message about
Benthic, click **Open Anyway** and confirm. You do this once: updates from
inside the app need no new approval. The download page lists the SHA-256
checksum of every release (`shasum -a 256 ~/Downloads/Benthic-*.dmg`), and you
can always [build Benthic from source](#build-from-source).

Benthic tells you when a new version is out and installs it in one click: it
downloads the disk image from benthic.isoglu.com, checks its SHA-256 against
the release manifest and the app's signature, replaces itself and restarts. If it cannot replace itself where it is (for example outside
Applications without write access), it opens the update in the Finder instead.
What changed is in [CHANGELOG.md](CHANGELOG.md).

On first launch a short assistant asks for your language, an e-mail address
(sent to Unpaywall, Crossref and OpenAlex as their etiquette asks), your
university and its proxy (EZproxy or OpenAthens), a download folder (default
`~/Documents/Benthic`) and an existing library to import.

A library or writing center can hand out its rules as one file: **Settings → Your
institution's house rules** loads a `.json` file with the institution's name, proxy
link, contact address, OpenAlex key, required citation style and ranking lists,
and nothing else. The format is described in `benthic/house.py`.

![First-run setup](docs/screenshots/setup.png)

## Connect your AI assistant (MCP)

Benthic's tools run on your Mac, so the app has to be installed. Then either
let the app connect your assistant, or install Benthic from the assistant.

### From the app

Open **Settings → AI connection** and pick your assistant:

| Assistant | What Benthic does |
|---|---|
| Claude Desktop | One click: Benthic writes `Benthic.mcpb` and Claude Desktop shows its install dialog |
| ChatGPT with Codex, Antigravity, Gemini CLI | One click: Benthic adds its entry to that program's configuration (`~/.codex/config.toml`, `~/.gemini/config/mcp_config.json`, `~/.gemini/settings.json`) and keeps a backup next to the file |
| Cursor, VS Code, LM Studio | One click opens that program's own install dialog |
| Claude Code, Codex CLI | A terminal command (`claude mcp add`, `codex mcp add`) |
| Grok Build | The command to register as a stdio server |
| ChatGPT, Gemini or Grok in the browser | A prompt for a clean source list to paste into Benthic; browser chats cannot start tools on your Mac |

These entries point to one launcher, `benthic-mcp.sh` in Benthic's data folder, which
sets the environment of this installation and finds the app again if it was moved.

### From your assistant

This repository is also a plugin marketplace. One command installs Benthic's
tools, plus a short skill that tells the assistant when to check references:

```bash
# Claude Code
claude plugin marketplace add isoglu/benthic && claude plugin install benthic@benthic

# Codex (CLI and the ChatGPT app)
codex plugin marketplace add isoglu/benthic && codex plugin add benthic@benthic

# Gemini CLI
gemini extensions install https://github.com/isoglu/benthic
```

In VS Code, run **Chat: Install Plugin From Source** with
`https://github.com/isoglu/benthic`. Any other assistant can start the fixed
command every installation carries:

```bash
claude mcp add benthic --scope user -- /Applications/Benthic.app/Contents/Resources/bin/benthic-mcp
codex mcp add benthic -- /Applications/Benthic.app/Contents/Resources/bin/benthic-mcp
```

The plugins find the app in `/Applications`, `~/Applications` or through
Spotlight; their files come from `scripts/make_plugins.py`.

| Tool | What the assistant does with it |
|---|---|
| `verify_references` | Check a reading list (invented, wrong DOI, retracted) |
| `fetch_papers` | Download real sources as open access into the library |
| `check_open_access` | Check without downloading whether an open-access copy exists |
| `get_fulltext` | Read a downloaded paper, page by page |
| `search_library` | Search the library, also per project |
| `create_project`, `list_projects`, `project_status` | Manage projects |
| `export_bibliography` | Bibliography as BibTeX, RIS or APA, Harvard, IEEE, DIN and more |
| `assess_references` | Health of a reference list: authenticity, age, venues, journal metrics |
| `find_sources` | Real papers for a claim, with the closest passage |
| `check_overlap` | Wording taken from the sources without quotation marks |
| `suggest_alternatives`, `corrected_bibliography` | Real papers for an invented entry, the corrected list |
| `get_job` | Collect the results of a job that is still running |

If the app is not running, the MCP server starts the backend itself and stops
it again with the assistant.

![Connecting an AI assistant in Benthic](docs/screenshots/ai-connect.png)

## Network and privacy

Benthic has no account, no telemetry and no server of its own. Settings, library,
history and downloads stay in `~/Library/Application Support/Benthic` and your
download folder. To check and fetch sources it calls these public services:
doi.org, Crossref, OpenAlex, arXiv, Unpaywall, Europe PMC, Semantic Scholar,
CORE and, with your key, Elsevier, plus the repositories and publishers where
these services say a PDF is hosted. For journal levels it asks the Finnish
Publication Forum (jufo-rest.csc.fi); you can turn that off in the settings. If an update address is set, it also reads
a small release manifest (JSON) from there and, when you update, downloads the
new disk image from the same server.

To confirm references without a DOI (magazine articles, chapters, books) it
also asks Semantic Scholar and Open Library by title and author.

These services learn the DOIs, titles and authors you check. If you enter an
e-mail address, Benthic sends it with its requests to Unpaywall, Crossref and
OpenAlex, as their etiquette asks, and to no other service.

The retraction watch sends the DOIs of your project sources to Crossref and
OpenAlex once a day (off in Projects, also per project). The DOAJ lists and, if you turn it on,
the Retraction Watch Hijacked Journal Checker are downloaded from Google Sheets
at most once a week; nothing about you is sent. Zotero is reached only on
127.0.0.1. OpenAlex gives every network a small free daily budget; with your
own free API key (Settings › Contact and access) large lists run without that
limit.

**Find sources** sends the statement you type (in English, translated on the Mac
if needed) to OpenAlex. For web sources Benthic opens the cited page and, if it
is gone, asks the Internet Archive (archive.org) for a copy. When you drop a link
on Grimpo, it opens the page once to read its DOI. Grimpo's screenshots and their
text recognition stay on the Mac; reading the open browser tab needs your
permission the first time (macOS asks). The on-device model hints and the
Zotero plug-in do not use the network.

## Build from source

Requirements: macOS 13 or later, Xcode Command Line Tools (for `swiftc`) and
[uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/isoglu/benthic.git
cd benthic
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

Run the web interface and open <http://127.0.0.1:8327>:

```bash
.venv/bin/python run.py
```

Build the native app (universal by default, `--native` for this Mac only):

```bash
./macos/build_app.sh
open dist/Benthic.app
```

The build downloads a standalone CPython through uv, installs the dependencies
into the bundle, checks that each of them is listed in
[THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), precompiles the bytecode and
signs the app ad hoc. `./macos/make_dmg.sh` then packs `dist/Benthic-<version>.dmg`.

### Tests and checks

```bash
.venv/bin/python -m unittest discover -s tests -t .
./scripts/trace_check.sh                 # source tree
./scripts/trace_check.sh dist/Benthic.app  # built app
```

`trace_check.sh` keeps private paths, personal addresses and a list of
unwanted terms out of the repository, including image metadata and the source
paths inside compiled bytecode.

## Extending Benthic

A plugin can add download routes that run after open access, only when the
user switches them on; AI tools never use them. Benthic loads your own plugins
from `~/Library/Application Support/Benthic/plugins`; a build can also bundle
one (`./macos/build_app.sh --plugin=DIR`). See
[docs/extending.md](docs/extending.md).

## Releasing

Official releases are signed ad hoc and not notarised. A release is:

```bash
./macos/build_app.sh
./macos/make_dmg.sh
./macos/make_release.sh      # dist/release.json, notes from both changelogs
```

Before that, a new version number goes into `benthic/__init__.py`,
`macos/Info.plist` and a new section at the top of both changelogs, and
`python3 scripts/make_plugins.py` carries it into the plugin files. A unit test
checks that all of them agree. `make_release.sh` also builds the Zotero plug-in
(`scripts/make_zotero_plugin.py`): `dist/benthic-zotero-<version>.xpi` goes
with the GitHub release, `dist/zotero-updates.json` to
`benthic.isoglu.com/zotero/updates.json`, where Zotero looks for updates.

With an Apple Developer ID, `./macos/sign_and_notarize.sh` signs the app with
the hardened runtime, notarises app and DMG and staples the tickets. It needs:

```bash
export BENTHIC_SIGN_IDENTITY="Developer ID Application: Your Name (TEAMID)"
export BENTHIC_NOTARY_PROFILE="benthic-notary"   # from: xcrun notarytool store-credentials
```

`--dry-run` signs ad hoc with the hardened runtime and builds the DMG without
uploading anything. The script refuses builds that contain plugins or carry a
different bundle identifier, and runs `trace_check.sh` on the bundle first.

## Project layout

```
run.py                  entry point for the web interface
benthic/app.py            Flask backend: jobs, settings, projects, export, MCP info
benthic/fetcher.py        download cascade: library, open access, extra routes
benthic/oa.py             open-access resolver (eight sources)
benthic/verify.py         reference check
benthic/document.py       whole theses: bibliography, citations, cross-check, quotations
benthic/latex.py          LaTeX projects: \cite keys, .bib entries
benthic/quotes.py         direct quotations against the full text
benthic/preprints.py      published versions of preprints
benthic/related.py        works your sources cite often
benthic/report.py         printable check report
benthic/watchfile.py      watch a thesis while writing
benthic/batch.py          batch check of a folder of submissions
benthic/quota.py          request counting, limits and the request log
benthic/style.py          citation style check
benthic/support.py        passages in a full text that come closest to a claim
benthic/finder.py         real papers for a claim (OpenAlex)
benthic/overlap.py        wording taken from the sources without quotation marks
benthic/integrity.py      signs of manipulation: hidden text, look-alike letters, tortured phrases
benthic/house.py          an institution's house rules file
benthic/clips.py          Grimpo's finds: screenshots, links, text
benthic/guide.py          the nine steps through a paper
benthic/watch.py          retraction watch for project sources
benthic/zotero.py         Zotero: send through the connector, scan the library
benthic/questionable.py   DOAJ lists and hijacked journal websites
benthic/ocr.py            optional Unlimited-OCR for scanned pages, when installed
benthic/refs.py           reference parser (LLM answers, BibTeX, RIS, Markdown)
benthic/routes.py         extension point for plugin routes
benthic/mcp_server.py     MCP server (standard library only)
benthic/connect.py        setup for AI assistants, one-click configuration entries
benthic/i18n.py           English and German (catalogue in benthic/locales/en.json)
benthic/static/           interface (HTML, CSS tokens, JavaScript), Grimpo in pet.html
zotero/                 Zotero plug-in (built by scripts/make_zotero_plugin.py)
skills/, .claude-plugin/,   plugins for Claude Code, Codex, VS Code and Gemini CLI
.codex-plugin/, .agents/
macos/                  Swift shell, build, DMG, signing and design assets
tests/                  unit tests (offline)
docs/draw.py            draws the sea in the README (python3 docs/draw.py)
docs/visuals.swift      draws the other README images in docs/ (swift docs/visuals.swift)
scripts/                trace check and notices generator
```

## Roadmap, ideas and support

What is planned, and which ideas have the most votes, is on the
[roadmap page](https://benthic.isoglu.com/roadmap/). Ideas are GitHub
issues with the `idea` label: open one with the **Idea** form and vote with 👍
or 👎. Bugs go in a **Bug report**. Outside code contributions are not
accepted for now; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

Copyright © 2026 Sinan Isoglu.

Benthic is free software under the
[GNU Affero General Public License, version 3](LICENSE) (AGPL-3.0-only): you
may use, study, change and share it. Anyone who distributes Benthic, or runs
a modified version as a network service, has to make the complete source of
their version available under the same licence. If the AGPL does not fit your use, for example
inside a closed product or service, ask about other licensing terms through
[isoglu.com](https://isoglu.com).

The app bundles CPython and several open-source libraries under their own
licences, listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and shown
in the app under **About Benthic** and **Settings → Updates → Licences and
notices**.

---

<p align="center"><sub>The sea and everybody in it are drawn by <a href="docs/draw.py">350 lines of Python</a>, not by an image model.<br>It is darker down there at night: switch GitHub to dark mode.</sub></p>
