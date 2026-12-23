# GEDCOM Lens

An interactive, browser-based GEDCOM viewer for family trees. The application runs completely locally in the browser (no server or upload required), works on desktop computers as well as smartphones/tablets, and includes features such as person search, focus view (ancestors/descendants), relationship calculation, duplicate detection, plausibility checks, and color-coding by country of birth or surname.

## Required & Optional Files

All files should be placed in the same directory:

* **`gedcom-lens.html`** *(required)* – The main application (UI, layout computation, and rendering logic). Can be opened directly by double-clicking in your browser.
* **`i18n.js`** *(required)* – Translation and localization strings for the user interface. Loaded by `gedcom-lens.html` and automatically included when bundling with `bundle_family_tree.py`.
* **`search.js`** *(required)* – Advanced person search logic (date parsing, immigration matching, and query evaluation). Loaded by `gedcom-lens.html` and automatically included when bundling with `bundle_family_tree.py`.
* **`family_tree.js`** *(recommended)* – The family tree data.
  * If a **`family_tree.js`** is present in the folder, the family tree loads automatically on startup and the "Open GEDCOM" buttons are hidden.
  * Alternatively, when served via a local web server, the app automatically looks for **`family_tree.ged`**, or you can select any `.ged` file manually via the Open button or drag & drop.
* **`countries.js`** *(recommended)* – Standard mapping table (`window.COUNTRIES_TEXT`) to automatically match birthplaces to countries and color-code individuals accordingly.
* **`mycountries.js`** *(optional, ignored by Git)* – Personal additions/overrides (`window.MY_COUNTRIES_TEXT`) that are **merged on top of `countries.js`**. Put only your own custom countries or regions here so you can update `countries.js` from the repository without merge conflicts.
* **`Photos/` with `Photos/photos.js`** *(optional)* – Folder for portrait photos. The `photos.js` file (`window.FOTOS`) maps GEDCOM IDs to their respective image files and optional crop rectangles.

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

1. Open `gedcom-lens.html` in a modern web browser.
2. If no `family_tree.js` is present, drag and drop a `.ged` file into the browser window or click **"Open GEDCOM …"**.

## Tools

* `bundle_family_tree.py`: Bundles `gedcom-lens.html`, `i18n.js`, `search.js`, `family_tree.js`, `countries.js`, optional `mycountries.js`, `Photos/photos.js`, and all photos into a single standalone HTML file (`gedcom-lens_complete.html`). Useful for easily sharing the family tree viewer.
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