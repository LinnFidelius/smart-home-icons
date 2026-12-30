<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/banner-dark.svg">
    <img src="assets/logo/banner.svg" alt="Smart Home Icons" width="520">
  </picture>
</p>

# Smart-Home-Icons

Drei Rubriken im einheitlichen Farbstil:

- **Symbole** für Smart Home, Energie, Homeserver, Getränke und Essen: jedes Symbol isometrisch (3D), flach (2D) und als einfarbige Linie im Stil der Home-Assistant-Icons, 3D und 2D auch ohne Hintergrund.
- **Icons** in vereinfachtem, flachem Stil, z. B. für kleine Kacheln: 2D mit und ohne Sockel.
- **App-Icons** als glänzende Kacheln für Apps und Repositorys, mit runden Ecken und randlos für den Home-Bildschirm.

![Übersicht Symbole](docs/uebersicht.png)

![Übersicht Icons](docs/icons.png)

![Übersicht App-Icons](docs/app-icons.png)

## Formate

| Ordner | Inhalt |
|---|---|
| `src/3d`, `src/2d` | Symbole: farbige SVG-Quellen (200 × 200), frei skalierbar; 3D als echte Isometrie |
| `src/mono` | Symbole: einfarbige Linien-Icons (24 × 24, `currentColor`), Grundlage für Home Assistant (`shi:`) |
| `frei/3d`, `frei/2d` | Symbole ohne Hintergrund (3D ohne Bodenplatte, 2D ohne Sockel), auf den Inhalt zugeschnitten, automatisch erzeugt |
| `png/3d`, `png/2d`, `png/3d-frei`, `png/2d-frei`, `png/mono` | PNG in 64 und 256 px |
| `cricut` | Symbole in 2D für Schneideplotter (z. B. Cricut): nur Flächen, eine Ebene je Farbe, 100 mm groß |
| `icons/src` | Icons: farbige SVG-Quellen (200 × 200) mit Sockel |
| `icons/frei` | Icons ohne Sockel, automatisch erzeugt |
| `icons/png/2d`, `icons/png/2d-frei` | Icons als PNG in 64 und 256 px |
| `icons/png/app` | Icons auf weißem Grund in 1024 px |
| `icons/cricut` | Icons für Schneideplotter, wie `cricut` |
| `apps/src` | App-Icons: farbige SVG-Kacheln (200 × 200) mit runden Ecken |
| `apps/voll` | App-Icons ohne runde Ecken, für Systeme, die selbst zuschneiden |
| `apps/png/64`, `256`, `512` | App-Icons als PNG |
| `apps/png/app` | App-Icons randlos in 512 px, dazu je eine Fassung `-maskable` mit Sicherheitsrand |

## Verwendung

- Webseiten und Apps: SVG direkt einbinden, z. B. `https://raw.githubusercontent.com/LinnFidelius/smart-home-icons/main/src/2d/pv.svg`
- Home Assistant als Icon-Set: über den Marketplace (Typ Dashboard) installieren, danach in jedem Symbolfeld `shi:<name>` eintragen, z. B. `shi:waermepumpe`
- Home Assistant, farbige Bilder lokal: dieselbe Installation liefert alle farbigen Varianten mit. In `custom:button-card` z. B.
  `show_entity_picture: true` und `entity_picture: "[[[ return window.shiBild?.('tv', '3d-frei') ]]]"`.
  Stile: `3d-frei` (Standard), `2d-frei`, `3d`, `2d`, `icon`, `icon-frei`, `app`. Kein Internet nötig, Aktualisierung über den Marketplace.
- Home Assistant: in der [Energiefluss Card](https://github.com/LinnFidelius/energiefluss-card) sind alle Symbole bereits eingebaut
- Plotter: Datei aus `cricut` in Design Space hochladen; jede Farbe ist eine eigene Ebene

## Bauen

`python3 tools/build.py` erzeugt PNGs, Varianten ohne Hintergrund, Cricut-Dateien und die Übersichten aus `src` und `icons/src` (benötigt `cairosvg`, `picosvg`, `Pillow`). Die App-Icons erzeugt vorher `python3 tools/app_icons.py` (benötigt Playwright).

## Feedback

Wünsche und Fehler gerne über [Issues](../../issues/new/choose) melden (GitHub-Konto nötig). In der Energiefluss Card führt auch der Link unten im Karten-Editor dorthin.

## Weitere Karten dieser Reihe

- [Shutter Plan](https://github.com/LinnFidelius/shutter-plan): Rollläden nach Sonne und Zeitfenster
- [Plug Card](https://github.com/LinnFidelius/plug-card): Steckdosen mit Leistung, Schalter und Verlauf
- [Energiefluss Card](https://github.com/LinnFidelius/energiefluss-card): Energiefluss im SMA-Stil
- [Server Card](https://github.com/LinnFidelius/server-card): Hypervisor und NAS auf einen Blick
- [Room Climate Card](https://github.com/LinnFidelius/room-climate-card): Raumklima nach Stockwerken

## Hinweise

- Alle Symbole wurden mit Claude (KI von Anthropic) erstellt und vom Betreiber des Repositorys geprüft.
- Allgemeine Darstellungen, keine Nachbildungen von Marken oder Logos.
- Ohne Gewähr; Nutzung auf eigene Verantwortung.

## Lizenz

MIT, siehe [LICENSE](LICENSE).
