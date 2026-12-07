# Tea-Rex Tattoo – Website

Statische Seite, kein Build nötig. Offene Platzhalter stehen in [ECKIGEN KLAMMERN].

## Kalender (rote Tage)
- Quelle: eigener Google-Kalender „Tea-Rex Termine“. Nur bestätigte Termine dort eintragen.
- `.github/workflows/kalender.yml` läuft stündlich, liest den geheimen iCal-Link aus dem
  Repo-Secret `CAL_ICS_URL` und schreibt nur die Daten nach `belegt.json` (keine Namen/Zeiten).
- Einrichten: Google Kalender › Einstellungen › „Tea-Rex Termine“ › „Geheime Adresse im iCal-Format“
  kopieren › GitHub-Repo › Settings › Secrets and variables › Actions › New secret `CAL_ICS_URL`.
- `belegt.json` enthält bis dahin Beispieltage.

## Formular
- Geplant: Tally (EU, Datei-Upload bis 10 MB pro Datei). Bis dahin zeigt `action` auf einen Platzhalter.

## Linkvorschau (WhatsApp)
- og.jpg ist das Vorschaubild. In .build.py steht BASE = endgültige Adresse; ändert sich die Adresse, dort anpassen und neu bauen.
