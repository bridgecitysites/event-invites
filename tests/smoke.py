"""Smoke test: open the maker, build an invitation file, open it, tap Open, check it renders.
Run from anywhere: python3 tests/smoke.py   (needs playwright and Chrome)"""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/usr/bin/google-chrome"
async def main():
    errs = []
    async with async_playwright() as p:
        kw = dict(args=["--no-sandbox"]); 
        if pathlib.Path(CHROME).exists(): kw["executable_path"] = CHROME
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1200, "height": 1500}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await pg.goto((ROOT / "index.html").as_uri()); await pg.wait_for_timeout(500)
        html = await pg.evaluate("buildInviteFile({f:'Sam',t:'Alex',h:'Dinner with me?',m:'Saturday at 7.',d:'',p:'The Cabin',a:'1 Main St',c:'',k:'sms',x:'confetti'},'',null)")
        out = ROOT / "tests" / "_smoke_invite.html"; out.write_text(html)
        q = await b.new_page(viewport={"width": 390, "height": 700}); q.on("pageerror", lambda e: errs.append(str(e)))
        await q.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await q.goto(out.as_uri()); await q.click("text=Open the card"); await q.wait_for_timeout(2500)
        n = await q.evaluate("document.querySelectorAll('.sheet').length"); left = await q.evaluate("document.querySelectorAll('.fxc').length")
        await b.close(); out.unlink()
    ok = n == 1 and left == 0 and not errs
    print("sheet", n, "overlay left", left, "errors", errs, "PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
asyncio.run(main())
