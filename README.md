# Meine Tagesringe

Persönlicher Tracker mit drei Tagesringen (Wasser, Training, Schritte), Workouts mit Timer und Körpermaßen mit Avatar.
Die App läuft komplett im Browser. Alle Einträge bleiben im Browser des Geräts gespeichert (Speicherschlüssel `tagesringe-v1`), es gibt keinen Server und keine Anmeldung.

## Was im Paket steckt

| Datei | Wofür |
|---|---|
| `index.html` | Die App selbst |
| `manifest.webmanifest`, `icons/` | App-Icon und Name für den Homescreen |
| `sw.js` | Offline-Modus: Die App öffnet auch ohne Netz |
| `fonts/` | Schrift Lexend, lokal statt von Google Fonts (Lizenz: `fonts/OFL.txt`) |
| `vendor/three.min.js` | 3D-Bibliothek für den 3D-Avatar (Lizenz: `vendor/three-LICENSE.txt`) |
| `tools/` | Hilfsskript, um eine neue `index.html` aus dem Claude-Projekt anzupassen |

## Online stellen mit GitHub Pages

1. Auf GitHub das Repo **tagesringe** öffnen.
2. **Settings › General**, ganz unten bei *Danger Zone*: **Change visibility › Change to public**.
   (GitHub Pages ist im kostenlosen Tarif nur für öffentliche Repos verfügbar. Öffentlich ist nur der App-Code, deine Einträge liegen nie auf GitHub.)
3. **Settings › Pages**: bei *Source* „Deploy from a branch“ wählen, Branch **main**, Ordner **/ (root)**, **Save**.
4. Nach ein bis zwei Minuten ist die App erreichbar unter
   `https://DEIN-GITHUB-NAME.github.io/tagesringe/`

## Aufs Handy holen

- **iPhone (Safari):** Adresse öffnen, Teilen-Symbol › **Zum Home-Bildschirm**.
- **Android (Chrome):** Adresse öffnen, Menü ⋮ › **App installieren** bzw. **Zum Startbildschirm hinzufügen**.

Beim ersten Öffnen fragt die App nach Name, Körperform, Größe und Tageszielen. Alles lässt sich später unter *Körper › Profil* ändern.

## Sicherung und Umzug

Unter *Körper › Sicherung*:

- **Daten exportieren** lädt eine Datei `tagesringe-sicherung-JJJJ-MM-TT.json` herunter.
- **Daten importieren** spielt so eine Datei wieder ein. Vorher zeigt die App, wie viele Tage und Messungen drin sind, und fragt nach, denn der Import ersetzt die Daten im Browser.

Wichtig:
- Jeder Browser hat seinen eigenen Speicher. Safari und die Homescreen-App, Handy und Laptop teilen sich die Daten **nicht**. Zum Wechseln: auf dem alten Gerät exportieren, auf dem neuen importieren (oder beim ersten Start „Sicherung laden“).
- Wer den Browserverlauf bzw. die Website-Daten löscht, löscht auch die Einträge. Deshalb ab und zu eine Sicherung herunterladen.
- **Daten aus der Claude-Version mitnehmen:** In der Claude-Version unter *Körper › Sicherung* auf **Daten exportieren** tippen und die Datei dann in der GitHub-Version importieren.

## Updates einspielen

Wenn es im Claude-Projekt eine neue `index.html` gibt (z. B. neue Workouts oder ein besserer Avatar), am einfachsten Claude bitten: „Spiel die neue index.html ins GitHub-Repo ein.“ Von Hand geht es so:

1. Die neue Datei anpassen:
   `python3 tools/github-patch.py neue/index.html index.html`
   Das Skript tauscht Google Fonts gegen die lokale Schrift, lädt three.js lokal und setzt den Block für Sicherung, Ersteinrichtung und Offline-Modus ein. Mehrfaches Ausführen schadet nicht.
2. In `sw.js` die Zeile `const VERSION = ...` hochzählen (z. B. `-1` → `-2`), damit die Handys die neue Fassung holen.
3. Beide Dateien auf GitHub hochladen (*Add file › Upload files*). Nach ein bis zwei Minuten ist das Update online; auf dem Handy die App einmal schließen und neu öffnen.

Das Datenformat `tagesringe-v1` bleibt bei Updates gleich, die Einträge bleiben erhalten.
