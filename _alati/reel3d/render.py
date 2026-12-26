import asyncio, sys, os
from playwright.async_api import async_playwright
a,b=int(sys.argv[1]),int(sys.argv[2]); os.makedirs('frames',exist_ok=True)
async def m():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await br.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file:///home/claude/reel3d/index.html"); await pg.wait_for_function("window.READY===true",timeout=60000)
        await pg.evaluate("document.fonts.ready"); await pg.evaluate("setT(0)")
        for i in range(a,b):
            await pg.evaluate(f"setT({i/30})"); await pg.screenshot(path=f"frames/f{i:05d}.jpg",type="jpeg",quality=92)
        await br.close()
asyncio.run(m())
