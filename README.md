# Spin the wheel

Android-app met draairaden die je zelf invult.

- Eén groot invulveld: elke regel is een keuze. Een regel met `#` begint een groepje met een eigen kleur.
- Per keuze een vinkje voor confetti, en keuzes aan- of uitzetten door erop te tikken.
- Draaien met de knop, of door het rad rond te swipen: harder swipen is langer draaien.
- Husselen: groepjes worden over het rad verspreid.
- Kansen per keuze of per groepje, met schuifjes; een groter stuk valt vaker.
- Bewaarde lijsten (de fruitlijst staat er al in) die je in elk rad kunt aanvinken.
- Een eigen foto in het midden van het rad, bij te snijden met schuiven en zoomen.
- Meerdere raden, die op de telefoon bewaard blijven. De app gebruikt geen internet.

## Bouwen
Elke push naar `main` bouwt via GitHub Actions een ondertekende APK en zet die als
release online (`Spinthewheel.apk`). Daarvoor moet de secret `SIGNING_PASSWORD`
in de repo staan (Settings → Secrets and variables → Actions).

De app zelf staat in `app/src/main/assets/index.html`. Lettertypen: Lilita One en Nunito
(SIL Open Font License, zie `licenses/`). Icoon: `tools/make_icon.py`.
