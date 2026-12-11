"""Smoke test for the locked page file.
Builds a locked invitation, checks the private text is not readable in the file,
opens it with the right code, with no code and with a wrong code, and decodes the card QR for every shape.
Run: python3 tests/smoke.py   (needs playwright, Chrome, and opencv-python for the QR part)"""
import asyncio, pathlib, sys, io
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/usr/bin/google-chrome"
SECRET = ["Alex", "Sam", "The Cabin", "1 Main St", "Saturday at 7", "555-0100"]
async def main():
    errs = []; fails = []
    async with async_playwright() as p:
        kw = dict(args=["--no-sandbox"])
        if pathlib.Path(CHROME).exists(): kw["executable_path"] = CHROME
        b = await p.chromium.launch(**kw)
        pg = await b.new_page(viewport={"width": 1200, "height": 1500}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await pg.goto((ROOT / "index.html").as_uri()); await pg.wait_for_timeout(500)
        key = await pg.evaluate("S.key"); rid = await pg.evaluate("S.rid")
        html = await pg.evaluate("buildLockedFile({f:'Sam',t:'Alex',h:'Dinner with me?',m:'Saturday at 7.',d:'',p:'The Cabin',a:'1 Main St',c:'555-0100',k:'sms',x:'confetti'},'',null,S.key)")
        leaked = [w for w in SECRET if w in html]
        if leaked: fails.append("plaintext leaked: %s" % leaked)
        out = ROOT / "tests" / "_smoke_invite.html"; out.write_text(html)
        async def open_with(hash_):
            q = await b.new_page(viewport={"width": 390, "height": 700}); q.on("pageerror", lambda e: errs.append(str(e)))
            await q.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
            await q.goto(out.as_uri() + hash_); await q.wait_for_timeout(600)
            txt = await q.inner_text("body"); has_open = await q.locator("text=Open the card").count()
            sheet = 0
            if has_open:
                await q.click("text=Open the card"); await q.wait_for_timeout(2500)
                sheet = await q.evaluate("document.querySelectorAll('.sheet').length"); txt = await q.inner_text("body")
            await q.close(); return has_open, sheet, txt
        ok_open, ok_sheet, ok_txt = await open_with("#k" + key)
        if not (ok_open and ok_sheet == 1 and "Dinner with me" in ok_txt): fails.append("right code did not open")
        sp_open, sp_sheet, sp_txt = await open_with("#k" + key[:8] + "%20" + key[8:])
        if not (sp_open and sp_sheet == 1): fails.append("code with a stray space should still open")
        n_open, _, n_txt = await open_with("")
        if n_open or "Dinner with me" in n_txt: fails.append("no code should not open")
        w_open, _, w_txt = await open_with("#kAAAAAAAAAAAAAAAAAAAAAA")
        if w_open or "Dinner with me" in w_txt: fails.append("wrong code should not open")
        # zoom control on a custom opening animation
        z = await pg.evaluate("""(function(){var d=document.createElement('div');document.body.appendChild(d);
          playFx(d,'custom',true,{src:'data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACwAAAAAAQABAAACAkQBADs=',kind:'image',mode:'full',zoom:60,px:20,py:80,secs:4,style:'fade'});
          var w=d.querySelector('.fxc'),i=w.querySelector('img');return {t:w.querySelector('.fxz').style.transform,pos:i.style.objectPosition,bg:w.style.background};})()""")
        if z["t"] != "scale(0.6)" or z["pos"] != "20% 80%" or not z["bg"]: fails.append("zoom control: %s" % z)
        # QR decode for each shape
        try:
            import cv2, numpy as np
            await pg.click("role=tab[name=\"4 Card\"]")
            for idx, shape in enumerate(["rect", "ship", "heart", "bone", "ticket"]):
                await pg.locator(".shp").nth(idx).click(); await pg.wait_for_timeout(600)
                png = await pg.evaluate("document.getElementById('card').toDataURL('image/png')")
                import base64
                arr = np.frombuffer(base64.b64decode(png.split(",")[1]), np.uint8); im = cv2.imdecode(arr, cv2.IMREAD_UNCHANGED)
                if im.shape[2] == 4:
                    bg = np.full(im.shape[:2] + (3,), 255, np.uint8); a = im[:, :, 3:4] / 255.0
                    im = (im[:, :, :3] * a + bg * (1 - a)).astype(np.uint8)
                val, _, _ = cv2.QRCodeDetector().detectAndDecode(im)
                want = "#k" + key
                print("QR", shape, "ok" if val.endswith(want) else "FAIL", val[:60])
                if not val.endswith(want): fails.append("QR decode " + shape)
        except ImportError:
            print("opencv not installed, QR decode skipped")
        await b.close(); out.unlink()
    print("errors", errs, "fails", fails)
    ok = not fails and not errs; print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
asyncio.run(main())
