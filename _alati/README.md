# Alati za Instagram objave e_lager.rs

- `base.py` – zajednički šablon (1080×1350, stil Škole ležajeva: logo, crvena linija, tabla, ptica, traka sa brendovima).
- `render.py` – `python3 render.py <modul> <izlazni_folder> [širina visina]` → slajd1.jpg, slajd2.jpg …
- `primeri/` – gotovi postovi (Škola #6, Za firme #1, reel „Pogodi ležaj“). Modul se kopira pored base.py pre renderovanja.
- `assets/` – logo, ptica (maskota.png), SKF/FAG/Timken, slike proizvoda.

Priprema (jednom po sesiji):
    cd _alati && npm i @fontsource/titillium-web && pip install playwright pillow --break-system-packages
Chrome: /usr/bin/google-chrome (render.py ga koristi).

## Poze maskote (25.12.2026)
Sve u `_alati/assets/`, providna pozadina:
- `maskota.png` – pokazuje prstom (original)
- `maskota_mase.png` – maše (pozdrav, Ko smo mi, Za firme)
- `maskota_palac.png` – palac gore (saveti, zaključci)
- `maskota_paket.png` – juri sa paketom (isporuka); linije brzine imaju bele ostatke, koristiti na beloj pozadini (`maskota_paket_bela.png` je original)
- `maskota_kljuc.png` – majstor sa ključem i ležajem (Škola ležajeva, montaža)
- `maskota_misli.png` – zamišljena (pitanja, Pogodi ležaj)
- `maskota_deda.png` – Deda Mraz (novogodišnja čestitka)
Nove poze pravi korisnik u AI generatoru slika po upitu (originalna ptica kao referenca), Claude skida pozadinu (rembg, model isnet-general-use).
