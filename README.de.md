# GEDCOM Lens

[English](README.md) | **Deutsch** | [Español](README.es.md)

Ein interaktiver, browserbasierter GEDCOM-Viewer für Stammbäume. Die Anwendung läuft vollständig lokal im Browser (kein Server und kein Upload erforderlich), funktioniert nahtlos auf Desktop-Computern sowie Smartphones und Tablets und kombiniert schnelles Canvas-Rendering mit leistungsstarken Genealogie-Analysewerkzeugen.

![GEDCOM Lens Screenshot](screenshot.png)

## Funktionen

### Interaktiver Stammbaum & Navigation
* **100 % lokal & privat:** Liest `.ged`-, `.gedcom`- oder `.txt`-Dateien direkt im Browser (unterstützt UTF-8, UTF-16 LE/BE, Windows-1252 sowie automatische Reparatur von Zeichencodierungsfehlern/Mojibake). Es wird niemals etwas hochgeladen.
* **Flüssiges Verschieben & Zoomen:** Zoomen per Mausrad, Verschieben per Drag & Drop, Pinch-to-Zoom auf Touchscreens sowie vollständige Tastaturnavigation (`Pfeiltasten`, `Shift` für schnelles Verschieben, `+`/`-`/`Bild↑`/`Bild↓`, `Pos1` zum Einpassen der gesamten Ansicht, `Esc` zum Schließen/Leeren).
* **Minimap:** Interaktive Übersichtskarte in der Ecke auf dem Desktop, die sich mit der aktiven Ansicht und Filtern aktualisiert; klicken oder ziehen, um sofort zu springen.
* **Gesamtansicht:** Zeichnet den gesamten verbundenen Baum mit eigenen Bahnkanälen zur Minimierung von Kreuzungen, plus einen optionalen Modus **„0 Kreuzungen erzwingen“**, der Referenz-Duplikatkarten (`↪`) einfügt.
* **Vorfahren- & Nachfahren-Ansicht:** Fokussierte Stammlinie rund um eine beliebige Person mit Schaltern für **Geschwister von Vorfahren** und **eigene Geschwister**, einer **Vorherige Person**-Verlaufsschaltfläche und Klick-zum-Neuaufbau-Navigation.
* **Fächertafel-Ansicht:** Visualisiert die Vorfahren einer Person als radiales halbkreisförmiges Fächerdiagramm über mehrere Generationen, sodass Linien, fehlende Vorfahren sowie Farbmuster nach Geburtsland oder Nachname auf einen Blick erkennbar sind. Ein Klick auf ein Segment zeigt die Person an.
* **Weltkarte:** Visualisiert Geburts- und Sterbeorte interaktiv auf einer Offline-Weltkarte (inkl. Zoom/Verschieben, Filter für *Beide*, *Geburtsorte* und *Sterbeorte*, Seitenleiste mit Personen pro Land sowie Unterstützung für `countries.js` und `mycountries.js`).
* **Responsives mobiles Design:** Kompakte obere Leiste, einklappbares Drawer-Menü, Bottom-Sheet-Infopanel und Fokus-Chip, speziell abgestimmt auf Smartphones und Tablets.
* **Designs & Mehrsprachigkeit:** Unterstützt die Designs **Auto**, **Hell** und **Dunkel** (folgt standardmäßig der Systemeinstellung) und wechselt live zwischen **Deutsch (DE)**, **Englisch (EN)** und **Spanisch (ES)**.

### Personendetails & Fokusmodus
* **Ausführliches Infopanel:** Zeigt vollständige Namen (einschließlich Ehenamen, Spitznamen und Aliassen), Geburts-, Tauf-, Sterbe- und Bestattungsereignisse, Beruf, Fakten, körperliche Beschreibungen, Wohnorte, Volkszählungseinträge, Ehen/Scheidungen, klickbare URLs in Notizen und einklappbare Quellenangaben mit GEDCOM-ID.
* **Porträtfotos:** Lädt und beschneidet Porträts automatisch aus `Photos/` über `Photos/photos.js`.
* **Fokusmodus:** Hebt **Beide**, **Vorfahren** oder **Nachfahren** der ausgewählten Person hervor, zoomt direkt auf den hervorgehobenen Teilbaum oder blendet mit **Nur Fokus** unverbundene Personen und Linien aus.
* **Ehe- & Jubiläums-Abzeichen:** Zeigt Heiratsdaten direkt auf den Verbindungslinien der Partner und hebt bevorstehende Geburtstage (`🎂`), Todestage (`🕯️`) und Hochzeitstage (`💍`) innerhalb der nächsten 10 Tage auf den Karten hervor (sowie innerhalb der nächsten 3 Tage in den globalen Statistiken).

### Suche & Verwandtschaftsrechner
* **Schnellsuche:** Sofortige Namenssuche direkt in der Kopfzeile mit Tastaturauswahl und Trefferanzahl.
* **Erweiterte Personensuche:** Erstelle gruppenbasierte **AND / OR / NOT**-Abfragen über Namen, Geburts-, Sterbe- und Heiratsdaten (exakt, Jahr oder Zeitraum), Orte, Wohnorte, Beruf, Religion, Ausbildung, Notizen, Quellen, Geschlecht, Einwanderung (auch abgeleitet) und mehr – mit optionaler Behandlung unsicherer Treffer sowie Sortierung nach Name oder Geburtsjahr.
* **Verwandtschaftsrechner:** Wähle zwei beliebige Personen (per Suche oder direktem Antippen im Baum), um Blutsverwandtschaft, Heiratsverbindungen, kürzeste Nicht-Blutsverbindungen, Generationenabstand und **mehrere Verwandtschaftspfade** (Ahnenschwund/Implex) inklusive interaktivem Pfaddiagramm zu berechnen.

### Farbcodierung & Legenden
* **Drei Farbmodi:** Färbe Karten nach **Geschlecht**, **Geburtsland** oder **Nachname** (unterstützt zusammengesetzte Nachnamen und Namenspartikel).
* **Interaktive Legende:** Klicke auf ein Land oder einen Nachnamen, um Treffer im Baum hervorzuheben und durchzuschalten (`◀` / `▶`).
* **Nicht zugeordnete Orte zuweisen:** Ordne unbekannte Geburtsorte direkt in der Oberfläche Ländern zu, speichere Aliase in `localStorage`, exportiere sie für `mycountries.js` und klicke auf **Tabelle neu laden**, um Änderungen sofort anzuwenden.

### Analyse & Datenqualität
* **Duplikaterkennung:** Finde potenzielle Duplikate per **Exakt**- oder **Fuzzy**-Abgleich (Jaro-Winkler) mit konfigurierbarer Jahrestoleranz, Namensähnlichkeitsschwelle, Geschlechts- und Geburtsortsprüfung sowie Bonus für gemeinsame Verwandte. Zeige Cluster als Vergleichsgraph oder prüfe ein **Verbindungsdiagramm** mit automatischen Hinweisen zur möglichen Ursache.
* **Plausibilitätsprüfung:** Prüft den Baum auf Fehler, Warnungen und Hinweise in vier Kategorien:
  * **Daten:** Geburt nach Tod, extremes Alter (>110 Jahre), Zukunftsdaten, Ereignisse vor Geburt oder nach Tod sowie Eheschließungen außerhalb der Lebensspanne eines Partners.
  * **Familie:** Kinder, die vor der Geburt oder nach dem Tod eines Elternteils geboren wurden (mit posthumer Toleranz für Väter), sowie ungewöhnlich junge oder alte Eltern.
  * **Namen & Formatierung:** Zweistellige Jahreszahlen, doppelte Leerzeichen in Namen und Ehenamen als Geburtsnamen.
  * **Duplikate / Mehrfacheinträge:** Mehrere Geburts-, Sterbe- oder Heiratsdatensätze für dieselbe Person oder dasselbe Paar.
* **Statistiken (Global & Pro Person):** Übersichtskennzahlen (Personen, Familien, Generationen, Fotos, Geschlechterverteilung, älteste/jüngste Person) und personenbezogene Auswertungen (Blutsverwandte, Vorfahren, Nachfahren, Voll-/Halbgeschwister, Ahnenschwund) sowie Länderverteilungs-Balkendiagramme, durchschnittliche/maximale Lebensspanne, durchschnittliche Kinderzahl pro Elternteil, Top-20-Nachnamen, -Vornamen, -Geburtsorte und bevorstehende Jubiläen.

## Erforderliche & optionale Dateien

Alle Dateien sollten im selben Verzeichnis liegen:

* **`gedcom-lens.html`** *(erforderlich)* – Die Hauptanwendung (Benutzeroberfläche, Layoutberechnung und Rendering-Logik). Kann direkt per Doppelklick im Browser geöffnet werden.
* **`i18n.js`** *(erforderlich)* – Übersetzungs- und Lokalisierungstexte für die Benutzeroberfläche. Wird von `gedcom-lens.html` geladen und beim Bündeln mit `bundle_gedcom_lens.py` automatisch eingebunden.
* **`search.js`** *(erforderlich)* – Logik der erweiterten Personensuche (Datumsparsing, Einwanderungsabgleich und Abfrageauswertung). Wird von `gedcom-lens.html` geladen und beim Bündeln mit `bundle_gedcom_lens.py` automatisch eingebunden.
* **`family_tree.js`** *(empfohlen)* – Die Stammbaumdaten.
  * Wenn eine **`family_tree.js`** im Ordner vorhanden ist, wird der Stammbaum beim Start automatisch geladen und die „GEDCOM öffnen“-Schaltflächen werden ausgeblendet.
  * Alternativ sucht die App bei Auslieferung über einen lokalen Webserver automatisch nach **`family_tree.ged`**, oder du wählst eine beliebige `.ged`-Datei manuell über die Öffnen-Schaltfläche bzw. per Drag & Drop aus.
* **`countries.js`** *(empfohlen)* – Standard-Zuordnungstabelle (`window.COUNTRIES_TEXT`), um Geburtsorte automatisch Ländern zuzuordnen und Personen entsprechend farblich zu codieren.
* **`world.js`** *(optional)* – Detailreiche Offline-Weltkartendaten (`window.WORLD_GEOJSON`) für die Weltkarten-Ansicht. Wenn sie fehlt, wird eine vereinfachte eingebaute Kontinent-Umrisskarte als Fallback verwendet.
* **`mycountries.js`** *(optional, von Git ignoriert)* – Persönliche Ergänzungen/Überschreibungen (`window.MY_COUNTRIES_TEXT`), die **über `countries.js` gelegt (zusammengeführt)** werden. Trage hier nur deine eigenen Länder oder Regionen ein, damit du `countries.js` aus dem Repository ohne Merge-Konflikte aktualisieren kannst.
* **`Photos/` mit `Photos/photos.js`** *(optional)* – Ordner für Porträtfotos. Die Datei `photos.js` (`window.PHOTOS`) ordnet GEDCOM-IDs ihren jeweiligen Bilddateien und optionalen Zuschnittsrechtecken zu.

### Länderzuordnungen anpassen (`mycountries.js`)

Um lokale Orte, historische Ortsnamen oder zusätzliche Schreibweisen hinzuzufügen, ohne die Standarddatei `countries.js` zu verändern, erstelle eine `mycountries.js` im selben Verzeichnis:

```js
window.MY_COUNTRIES_TEXT = `
[Countries]
# Bei Bedarf zusätzliche Ländernamen oder Schreibweisen hier ergänzen

[Regions]
Germany = meine heimatstadt, ein anderes dorf
`;
```

Einträge in `mycountries.js` werden mit `countries.js` zusammengeführt (du kannst nicht zugeordnete Orte aus der Legende exportieren und unter `[Regions]` einfügen). Da `mycountries.js` in `.gitignore` steht, werden deine persönlichen Einträge nicht nach Git eingecheckt.

Klicke nach dem Bearbeiten von `mycountries.js` (oder `countries.js`) in der Legende auf **„Tabelle neu laden“**, um die Änderungen sofort zu übernehmen.

## Verwendung

### 1. Dateien herunterladen

Lade **`gedcom-lens.html`** zusammen mit **allen `*.js`-Dateien** aus dem Repository herunter und lege sie im **selben Ordner** auf deinem Computer ab:

* `gedcom-lens.html`
* `i18n.js`
* `search.js`
* `countries.js`
* *(optional)* `world.js` – detailreiche Offline-Weltkartendaten
* *(optional)* `mycountries.js` – deine persönlichen Länder-/Regionsergänzungen
* *(optional)* `family_tree.js` – vorkonvertierte Stammbaumdaten (erstellt mit `ged_to_js.py`)
* *(optional)* `Photos/`-Ordner mit `Photos/photos.js` und deinen Porträtbildern

> **Wichtig:** Öffne `gedcom-lens.html` nicht allein ohne die `*.js`-Dateien im selben Ordner – Übersetzungen, Suche und Länder-Farbcodierung funktionieren nur dann, oder wenn du ein eigenständiges Bundle erstellst (siehe Option B unten).

### 2. GEDCOM Lens starten

Du hast drei Möglichkeiten, den Viewer zu starten und zu teilen:

#### Online direkt im Browser öffnen

Rufe **[https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html](https://rolandscholz.github.io/GEDCOM-Lens/gedcom-lens.html)** direkt im Browser auf und lade anschließend deine `.ged`-Datei per Drag & Drop oder über **„Öffnen …“**.

#### Option A: `gedcom-lens.html` lokal direkt öffnen (empfohlen für die lokale Nutzung)

1. Doppelklicke auf **`gedcom-lens.html`**, um die Datei in einem modernen Browser zu öffnen (Chrome, Edge, Firefox, Safari).
2. Lade deinen Stammbaum:
   * **Automatisches Laden:** Wenn `family_tree.js` im selben Ordner liegt, wird sie beim Start automatisch geladen. (Über einen lokalen Webserver wird auch `family_tree.ged` automatisch geladen, sofern vorhanden.)
   * **Manuelles Laden:** Wenn keine `family_tree.js` vorhanden ist, ziehe eine `.ged`- (oder `.gedcom`- / `.txt`-) Datei per **Drag & Drop** auf das Browserfenster oder klicke in der Symbolleiste auf **„Öffnen …“** / **„GEDCOM öffnen …“**, um sie von deiner Festplatte auszuwählen.
3. Alles läuft lokal in deinem Browser – es werden keine Daten auf einen Server hochgeladen.

#### Option B: Eine einzige eigenständige Datei erstellen (`gedcom-lens_complete.html`)

Wenn du eine **einzelne HTML-Datei** möchtest, die sich leicht auf ein Smartphone kopieren, an Verwandte senden oder ohne die begleitenden `*.js`-Dateien und den `Photos/`-Ordner öffnen lässt, bündle alles mit **`bundle_gedcom_lens.py`** (erfordert Python 3):

1. Stelle sicher, dass `gedcom-lens.html`, alle `*.js`-Dateien (und optional `Photos/`) im selben Ordner wie `bundle_gedcom_lens.py` liegen.
2. Öffne ein Terminal (Eingabeaufforderung, PowerShell oder Bash) in diesem Ordner und führe folgenden Befehl aus:
   ```bash
   python bundle_gedcom_lens.py
   ```
   *(Optionale Parameter: `--dir <Ordner>` für ein anderes Quellverzeichnis, `--out <Dateiname.html>` für einen eigenen Ausgabedateinamen.)*
3. Dadurch entsteht **`gedcom-lens_complete.html`**, in die alle JavaScript-Dateien (und ggf. Fotos aus `Photos/`) direkt eingebettet sind.
4. Öffne **`gedcom-lens_complete.html`** in einem beliebigen modernen Browser. Wenn beim Bündeln eine `family_tree.js` vorhanden war, öffnet sich der Baum sofort; andernfalls ziehe deine `.ged`-Datei per Drag & Drop ins Browserfenster oder klicke auf **„Öffnen …“**.

### 3. Kurze Tipps für die Bedienung

* **Navigieren:** Ziehen zum Verschieben, scrollen (oder auf Touchscreens pinchen) zum Zoomen, oder `Pfeiltasten` sowie `+` / `-` / `Pos1` nutzen.
* **Person untersuchen:** Klicke oder tippe auf ein beliebiges Kästchen, um das Infopanel zu öffnen und Vorfahren sowie Nachfahren hervorzuheben.
* **Ansichten & Analysen entdecken:** Nutze das Menü **Ansichten** (*Gesamtansicht*, *Vorfahren & Nachfahren*, *Fächertafel*, *Verwandtschaft*), die Schaltfläche **Suche** für erweiterte Abfragen sowie das Menü **Analyse** (*Duplikate*, *Plausibilität*, *Statistiken*).
* **Farbe, Design oder Sprache wechseln:** Über die Auswahlmenüs in der oberen Leiste (bzw. das `☰`-Menü auf Mobilgeräten) wechselst du zwischen Geschlecht/Land/Nachname, den Designs Auto/Hell/Dunkel sowie DE/EN/ES.

## Werkzeuge

* `bundle_gedcom_lens.py`: Bündelt `gedcom-lens.html`, `i18n.js`, `search.js`, `family_tree.js`, optional `world.js`, `countries.js`, optional `mycountries.js`, `Photos/photos.js` und alle Fotos in eine einzige eigenständige HTML-Datei (`gedcom-lens_complete.html`). Praktisch zum einfachen Teilen des Stammbaum-Viewers.
* `download_photos.py`: Extrahiert alle Fotolinks aus einer GEDCOM-Datei und lädt sie in das Unterverzeichnis `Photos` herunter.
* `ged_to_js.py`: Konvertiert eine GEDCOM-Datei (`family_tree.ged`) in eine JS-Datei (`family_tree.js`), die direkt von `gedcom-lens.html` geladen werden kann.

### Pillow installieren (für automatische Größenänderung in `download_photos.py`)

Damit `download_photos.py` heruntergeladene Fotos standardmäßig in der Größe anpasst und Zuschnittsrechtecke einrechnet, wird **Pillow** benötigt. Ohne Pillow läuft das Skript trotzdem, speichert die Bilder aber unverändert.

* **Windows 11 (Eingabeaufforderung / PowerShell):**
  ```powershell
  python -m pip install --upgrade pip
  python -m pip install pillow
  ```

## Tests ausführen

Das Verzeichnis `tests/` enthält schlanke Unit-Tests ohne externe Abhängigkeiten.

* **Python-Tests** (Werkzeuge & `i18n.js`-Schlüsselparität):
  ```powershell
  python -m unittest discover -s tests -v
  ```
* **JavaScript-Logiktests** (erfordert Node.js 18+; optional):
  ```powershell
  node --test tests/test_viewer_logic.mjs
  ```