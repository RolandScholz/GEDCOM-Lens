# GEDCOM Lens

**English** | [Deutsch](README.de.md) | [Español](README.es.md)

An interactive, browser-based GEDCOM viewer for family trees. The application runs completely locally in the browser (no server or upload required), works seamlessly on desktop computers as well as smartphones and tablets, and combines fast canvas rendering with powerful genealogy analysis tools.

![GEDCOM Lens Screenshot](screenshot.png)

## Features

### Interactive Family Tree & Navigation
* **100% Local & Private:** Reads `.ged`, `.gedcom`, or `.txt` files directly in your browser (supports UTF-8, UTF-16 LE/BE, Windows-1252, and automatic mojibake repair). Nothing is ever uploaded.
* **Smooth Pan & Zoom:** Mouse wheel zooming, click-and-drag panning, touch pinch-to-zoom, and full keyboard navigation (`Arrow` keys, `Shift` for fast pan, `+`/`-`/`PageUp`/`PageDown`, `Home` to fit all, `Esc` to close/clear).
* **Minimap:** Interactive overview map in the corner on desktop that updates with the active view and filters; click or drag to jump instantly.
* **Full Chart View:** Renders the entire connected tree with dedicated lane channels to minimize crossings, plus an optional **"Force 0 crossings"** mode that introduces reference duplicate cards (`↪`).
* **Ancestors & Descendants View:** Focused lineage chart centered on any person with toggles for **siblings of ancestors** and **own siblings**, a **Previous person** history button, and click-to-rebuild navigation.
* **Fan Chart View:** Visualizes an individual's ancestors as a radial semicircular fan chart spanning multiple generations, making it easy to spot lineage branches, missing ancestors, and birth-country or surname color patterns at a glance. Click any wedge to inspect that person.
* **World Map:** Interactively visualizes birth and death places on an offline world map (with pan/zoom, filters for *Both*, *Birth places*, and *Death places*, a side panel listing people per country, and support for `countries.js` and `mycountries.js`).
* **Responsive Mobile UI:** Compact top bar, collapsible drawer menu, bottom-sheet person info panel, and focus chip tailored for smartphones and tablets.
* **Themes & Multi-Language:** Supports **Auto**, **Light**, and **Dark** themes (follows system preference by default) and switches live between **German (DE)**, **English (EN)**, and **Spanish (ES)**.

### Person Details & Focus Mode
* **Rich Info Panel:** Displays full names (including married names, nicknames, and aliases), birth/baptism/death/burial events, occupation, facts, physical descriptions, residences, census entries, marriages/divorces, clickable URLs in notes, and collapsible source citations with the GEDCOM ID.
* **Portrait Photos:** Automatically loads and crops portraits from `Photos/` via `Photos/photos.js`.
* **Focus Mode:** Highlight **Both**, **Ancestors**, or **Descendants** of the selected person, zoom directly to the highlighted subgraph, or enable **Focus only** to hide unrelated individuals and lines.
* **Marriage & Anniversary Badges:** Shows marriage dates directly on spouse lines and highlights upcoming birthdays (`🎂`), death anniversaries (`🕯️`), and wedding anniversaries (`💍`) within the next 10 days on cards (and within the next 3 days in global statistics).

### Search & Relationship Finder
* **Quick Search:** Instant name search right in the header with keyboard selection and hit counts.
* **Advanced Person Search:** Build multi-group **AND / OR / NOT** queries across names, birth/death/marriage dates (exact, year, or range), places, residences, occupation, religion, education, notes, sources, gender, immigration (including inferred), and more, with optional uncertain-match handling and sorting by name or birth year.
* **Relationship Calculator:** Pick any two people (via search or tapping directly on the tree) to compute blood relationships, marriage links, shortest non-blood connection paths, generation distance, and **multiple relationship paths** (pedigree collapse), complete with an interactive path diagram.

### Color-Coding & Legends
* **Three Color Modes:** Color cards by **Gender**, **Birth country**, or **Surname** (handles compound surnames and particles).
* **Interactive Legend:** Click any country or surname to highlight and cycle through matches (`◀` / `▶`) across the tree.
* **Unmatched Place Assignment:** Assign unrecognized birthplaces to countries directly in the UI, save aliases in `localStorage`, export them for `mycountries.js`, and click **Reload table** to apply edits live.

### Analysis & Data Quality
* **Duplicate Detection:** Find potential duplicates using **Exact** or **Fuzzy** (Jaro-Winkler) matching with configurable year tolerance, name similarity threshold, gender check, birthplace check, and shared-relative bonus. View clusters as a comparison graph or inspect a **connection diagram** with automated hints explaining why duplicates may have occurred.
* **Plausibility Check:** Audits the tree for errors, warnings, and info notices across four categories:
  * **Dates:** Birth after death, extreme ages (>110 years), future dates, events before birth or after death, and marriages outside a partner's lifespan.
  * **Family:** Children born before a parent's birth or after a parent's death (with posthumous allowance for fathers), and unusually young or old parents.
  * **Names & Formatting:** Two-digit years, double spaces in names, and married names entered as maiden names.
  * **Duplicates / Multiples:** Multiple birth, death, or marriage records for the same person or couple.
* **Statistics (Global & Per-Person):** View overview KPIs (people, families, generations, photos, gender split, oldest/youngest born) and per-person breakdowns (blood relatives, ancestors, descendants, full/half siblings, pedigree collapse) along with country distribution bar charts, average/maximum lifespan, average children per parent, top 20 surnames, given names, birthplaces, and upcoming anniversaries.

## Required & Optional Files

All files should be placed in the same directory:

* **`gedcom-lens.html`** *(required)* – The main application (UI, layout computation, and rendering logic). Can be opened directly by double-clicking in your browser.
* **`i18n.js`** *(required)* – Translation and localization strings for the user interface. Loaded by `gedcom-lens.html` and automatically included when bundling with `bundle_gedcom_lens.py`.
* **`search.js`** *(required)* – Advanced person search logic (date parsing, immigration matching, and query evaluation). Loaded by `gedcom-lens.html` and automatically included when bundling with `bundle_gedcom_lens.py`.
* **`family_tree.js`** *(recommended)* – The family tree data.
  * If a **`family_tree.js`** is present in the folder, the family tree loads automatically on startup and the "Open GEDCOM" buttons are hidden.
  * Alternatively, when served via a local web server, the app automatically looks for **`family_tree.ged`**, or you can select any `.ged` file manually via the Open button or drag & drop.
* **`countries.js`** *(recommended)* – Standard mapping table (`window.COUNTRIES_TEXT`) to automatically match birthplaces to countries and color-code individuals accordingly.
* **`world.js`** *(optional)* – High-detail offline world map data (`window.WORLD_GEOJSON`) for the World Map view. If omitted, a simplified built-in continent outline is used as a fallback.
* **`mycountries.js`** *(optional, ignored by Git)* – Personal additions/overrides (`window.MY_COUNTRIES_TEXT`) that are **merged on top of `countries.js`**. Put only your own custom countries or regions here so you can update `countries.js` from the repository without merge conflicts.
* **`Photos/` with `Photos/photos.js`** *(optional)* – Folder for portrait photos. The `photos.js` file (`window.PHOTOS`) maps GEDCOM IDs to their respective image files and optional crop rectangles.

### Customizing Country Mappings (`mycountries.js`)

To add local cities, historic place names, or extra spellings without editing the standard `countries.js`, create a `mycountries.js` in the same directory:

```js
window.MY_COUNTRIES_TEXT = `
[Countries]
# Add extra country names or spellings here if needed

[Regions]
Germany = my hometown, another village
`;
```

Entries in `mycountries.js` are merged with `countries.js` (you can also export unmatched places assigned in the UI via the legend and paste them under `[Regions]`). Because `mycountries.js` is listed in `.gitignore`, your personal entries will not be committed to Git.

After editing `mycountries.js` (or `countries.js`), click **"Reload table"** in the legend to apply the changes immediately.

## Usage

### 1. Download the Files

Download **`gedcom-lens.html`** together with **all `*.js` files** from the repository and place them in the **same folder** on your computer:

* `gedcom-lens.html`
* `i18n.js`
* `search.js`
* `countries.js`
* *(optional)* `world.js` – high-detail offline world map data
* *(optional)* `mycountries.js` – your personal country/region additions
* *(optional)* `family_tree.js` – pre-converted family tree data (created with `ged_to_js.py`)
* *(optional)* `Photos/` folder containing `Photos/photos.js` and your portrait images

> **Important:** Do not open `gedcom-lens.html` on its own without the `*.js` files in the same folder—translations, search, and country color-coding will not work unless you create a standalone bundle (see Option B below).

### 2. Run GEDCOM Lens

You have three options to start and share the viewer:

#### Open Directly Online

Launch **[https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html](https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html)** directly in your browser, then load your `.ged` file via drag & drop or **"Open …"**.

#### Option A: Open `gedcom-lens.html` Directly (Recommended for Local Use)

1. Double-click **`gedcom-lens.html`** to open it in a modern web browser (Chrome, Edge, Firefox, Safari).
2. Load your family tree:
   * **Automatic load:** If `family_tree.js` is in the same folder, it loads automatically on startup. (When using a local web server, `family_tree.ged` is also loaded automatically if present.)
   * **Manual load:** If no `family_tree.js` is present, **drag and drop** a `.ged` (or `.gedcom` / `.txt`) file onto the browser window, or click **"Open …"** / **"Open GEDCOM …"** in the toolbar to select it from your disk.
3. Everything runs locally in your browser—no data is uploaded to any server.

#### Option B: Create a Single Standalone File (`gedcom-lens_complete.html`)

If you want a **single HTML file** that you can easily copy to a smartphone, send to relatives, or open without keeping the `*.js` files and `Photos/` folder alongside it, bundle everything using **`bundle_gedcom_lens.py`** (requires Python 3):

1. Make sure `gedcom-lens.html`, all `*.js` files (and optionally `Photos/`) are in the same folder as `bundle_gedcom_lens.py`.
2. Open a terminal (Command Prompt, PowerShell, or Bash) in that folder and run:
   ```bash
   python bundle_gedcom_lens.py
   ```
   *(Optional flags: `--dir <folder>` to specify a different source directory, `--out <filename.html>` to choose a custom output filename.)*
3. This creates **`gedcom-lens_complete.html`**, which embeds all JavaScript files (and any photos from `Photos/`) directly inside one HTML file.
4. Open **`gedcom-lens_complete.html`** in any modern browser. If `family_tree.js` was present during bundling, the tree opens immediately; otherwise, drag and drop your `.ged` file into the browser window or click **"Open …"**.

### 3. Quick Tips Once Open

* **Navigate:** Drag to pan, scroll (or pinch on touchscreens) to zoom, or use the `Arrow` keys and `+` / `-` / `Home`.
* **Inspect a person:** Click or tap any box to open the info panel and highlight their ancestors and descendants.
* **Explore views & analysis:** Use the **Views** menu (*Full Chart*, *Ancestors & Descendants*, *Fan Chart*, *Relationship*), the **Search** button for advanced queries, and the **Analysis** menu (*Duplicates*, *Plausibility*, *Statistics*).
* **Switch color, theme, or language:** Use the dropdowns in the top bar (or the `☰` menu on mobile) to change between Gender/Country/Surname coloring, Auto/Light/Dark themes, and DE/EN/ES.

## Tools

* `bundle_gedcom_lens.py`: Bundles `gedcom-lens.html`, `i18n.js`, `search.js`, `family_tree.js`, optional `world.js`, `countries.js`, optional `mycountries.js`, `Photos/photos.js`, and all photos into a single standalone HTML file (`gedcom-lens_complete.html`). Useful for easily sharing the family tree viewer.
* `download_photos.py`: Extracts all photo links from a GEDCOM file and downloads them into the `Photos` subdirectory.
* `ged_to_js.py`: Converts a GEDCOM file (`family_tree.ged`) into a JS file (`family_tree.js`) that can be loaded directly by `gedcom-lens.html`.

### Installing Pillow (for automatic resizing in `download_photos.py`)

For `download_photos.py` to resize downloaded photos and bake in crop rectangles by default, **Pillow** is required. Without Pillow, the script will still run, but it will save the images unresized.

* **Windows 11 (Command Prompt / PowerShell):**
  ```powershell
  python -m pip install --upgrade pip
  python -m pip install pillow
  ```

## Running Tests

The `tests/` directory contains lightweight, zero-dependency unit tests.

* **Python tests** (tools & `i18n.js` key parity):
  ```powershell
  python -m unittest discover -s tests -v
  ```
* **JavaScript logic tests** (requires Node.js 18+; optional):
  ```powershell
  node --test tests/test_viewer_logic.mjs
  ```