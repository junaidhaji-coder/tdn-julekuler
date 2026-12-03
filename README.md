# TDN Julekuler 2026/27

Offentlig aksjekonkurranse for TDN Direkt. Alle med lenken kan se og redigere, uten innlogging.

- **Nettside:** GitHub Pages (`index.html`)
- **Kurser og utbytte:** yfinance via GitHub Actions hver time 09:41–17:41 man–fre (`tools/update.py` → `data/market.json`)
- **Deltakere og aksjevalg:** Google Sheet + Apps Script (`apps-script/Code.gs`)

## Oppsett (ca. 10 min)

### 1. Google Sheet (lagring)
1. Opprett et nytt Google Sheet, f.eks. «TDN Julekuler».
2. **Utvidelser → Apps Script**. Slett innholdet og lim inn alt fra `apps-script/Code.gs`. Lagre.
3. Velg funksjonen `setup` i menyen øverst og trykk **Kjør**. Godkjenn tilgang. Arket «Deltakere» opprettes med de fem deltakerne.
4. **Distribuer → Ny distribusjon → Nettapp**. Kjør som: **Meg**. Hvem har tilgang: **Alle**. Trykk Distribuer.
5. Kopier URL-en som slutter på `/exec`.

### 2. GitHub (nettside og kursoppdatering)
1. Opprett et nytt **offentlig** repo, f.eks. `tdn-julekuler`.
2. **Add file → Upload files**: last opp `index.html`, `config.json`, `README.md` og mappene `data`, `tools` og `apps-script`.
3. Arbeidsflyten må legges inn separat (mapper som starter med punktum blir ofte hoppet over ved opplasting): **Add file → Create new file**, skriv `.github/workflows/update.yml` som filnavn og lim inn innholdet fra filen.
4. Rediger `config.json` og lim inn URL-en fra steg 1.5: `{"api": "https://script.google.com/macros/s/…/exec"}`
5. **Settings → Pages**: Source = *Deploy from a branch*, Branch = `main`, mappe `/ (root)`.
6. **Settings → Actions → General → Workflow permissions**: velg *Read and write permissions*.
7. **Actions → Oppdater markedsdata → Run workflow** for en første kjøring.

Siden ligger på `https://<brukernavn>.github.io/tdn-julekuler/`.

## Godt å vite
- Universet dekker alle ~285 aksjer på Oslo Børs, så nye valg får kurs umiddelbart. Tickere utenfor universet hentes ved neste timeskjøring.
- GitHub kan forsinke planlagte kjøringer med 5–30 min. Kjøringen 17:41 registrerer offisiell sluttkurs.
- Fristene håndheves på serveren: førsterundevalg låses 10.12 kl. 16:25, bytte stenger 23.12 kl. 16:00, sletting er stengt etter start.
- Etter 08.01.2027 stopper oppdateringene, og stillingen er fryst på sluttkurs 08.01.
- Endrer du `Code.gs` senere: **Distribuer → Administrer distribusjoner → Rediger → Ny versjon**, så URL-en forblir den samme.
- Ingen innlogging betyr at alle med lenken kan endre alle deltakere. Endringene logges med tidspunkt i arket (kolonne `updated`).
