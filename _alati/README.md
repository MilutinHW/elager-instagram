# Alati za Instagram objave e_lager.rs

- `base.py` – zajednički šablon (1080×1350, stil Škole ležajeva: logo, crvena linija, tabla, ptica, traka sa brendovima).
- `render.py` – `python3 render.py <modul> <izlazni_folder> [širina visina]` → slajd1.jpg, slajd2.jpg …
- `primeri/` – gotovi postovi (Škola #6, Za firme #1, reel „Pogodi ležaj“). Modul se kopira pored base.py pre renderovanja.
- `assets/` – logo, ptica (maskota.png), SKF/FAG/Timken, slike proizvoda.

Priprema (jednom po sesiji):
    cd _alati && npm i @fontsource/titillium-web && pip install playwright pillow --break-system-packages
Chrome: /usr/bin/google-chrome (render.py ga koristi).
