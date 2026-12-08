"""python3 render.py <modul> <izlazni_folder> [širina visina]  -> slajd1.jpg, slajd2.jpg ..."""
import sys, os, importlib, asyncio
from playwright.async_api import async_playwright
from PIL import Image

mod, out = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 1080
h = int(sys.argv[4]) if len(sys.argv) > 4 else 1350
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
slides = importlib.import_module(mod).SLIDES
os.makedirs(out, exist_ok=True)


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": w, "height": h})
        for i, html in enumerate(slides, 1):
            f = os.path.join(out, f"_s{i}.html")
            open(f, "w").write(html)
            await pg.goto("file://" + os.path.abspath(f))
            await pg.evaluate("document.fonts.ready")
            png = os.path.join(out, f"_s{i}.png")
            await pg.screenshot(path=png)
            Image.open(png).convert("RGB").save(os.path.join(out, f"slajd{i}.jpg"), "JPEG", quality=92)
            os.remove(png)
        await b.close()

asyncio.run(main())
print("ok")
