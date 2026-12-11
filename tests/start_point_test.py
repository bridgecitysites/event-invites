"""Start-point test: a GIF whose frames change colour every half second, and a video that is red for 2 s then blue for 2 s.
Starting the GIF at 1.0 s must show blue first (not red). Starting the video at 3 s must show blue. Starting at 0 shows red.
Needs ffmpeg, Pillow, playwright, Chrome."""
import asyncio, pathlib, subprocess, sys, tempfile
from PIL import Image
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
tmp = pathlib.Path(tempfile.mkdtemp())
COLORS = [(230, 30, 30), (30, 200, 30), (30, 30, 230), (230, 230, 30), (30, 230, 230), (230, 30, 230)]
frames = [Image.new("RGB", (64, 64), c) for c in COLORS]
frames[0].save(tmp / "c.gif", save_all=True, append_images=frames[1:], duration=500, loop=0)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", "color=c=red:s=128x128:d=2:r=15", "-f", "lavfi", "-i", "color=c=blue:s=128x128:d=2:r=15",
                "-filter_complex", "[0][1]concat=n=2:v=1:a=0,format=yuv420p", "-c:v", "libx264", str(tmp / "v.mp4")], check=True)
def dom(rgb):
    r, g, b = rgb[:3]; return "red" if r > 150 and g < 100 and b < 100 else "cyan" if g > 150 and b > 150 and r < 100 else "green" if g > 150 and r < 100 else "blue" if b > 150 and r < 100 and g < 100 else "other:%s" % (rgb,)
async def main():
    fails = []; errs = []
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
        pg = await b.new_page(viewport={"width": 1200, "height": 1000}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await pg.goto((ROOT / "index.html").as_uri()); await pg.wait_for_timeout(500)
        await pg.click('role=tab[name="3 Opening"]')
        # ---- GIF ----
        await pg.set_input_files("#xpic", str(tmp / "c.gif")); await pg.wait_for_timeout(1500)
        vis = await pg.is_visible("#xtw"); secs0 = await pg.input_value("#xs")
        if not vis: fails.append("start control hidden for GIF (ImageDecoder missing?)")
        for start, want in [(0, "red"), (1.0, "blue"), (2.0, "cyan")]:
            res = await pg.evaluate("""(function(st){var d=document.createElement('div');d.style.cssText='position:fixed;left:0;top:0;width:200px;height:200px;z-index:99';document.body.appendChild(d);
              window.__d=d; playFx(d,'custom',true,{src:S.fxSrc,kind:'image',mode:'full',zoom:100,px:50,py:50,start:st,secs:6,style:'fade'}); return true})(%s)""" % start)
            await pg.wait_for_timeout(350)
            kind = await pg.evaluate("(function(){var c=window.__d.querySelector('canvas,img');return c?c.tagName:'none'})()")
            if start == 0: got = "img" if kind == "IMG" else kind
            else:
                px = await pg.evaluate("(function(){var c=window.__d.querySelector('canvas');if(!c)return null;var x=c.getContext('2d').getImageData(10,10,1,1).data;return [x[0],x[1],x[2]]})()")
                got = dom(px) if px else "no canvas"
            ok = (start == 0 and kind == "IMG") or (start == 1.0 and got == "blue") or (start == 2.0 and got == "cyan")
            print("gif start", start, "->", kind, got, "ok" if ok else "FAIL")
            if not ok: fails.append("gif start %s" % start)
            await pg.evaluate("window.__d.remove()")
        # ---- video ----
        await pg.click('role=button[name="Remove"] >> nth=-1') if False else None
        await pg.set_input_files("#xpic", str(tmp / "v.mp4")); await pg.wait_for_timeout(1500)
        if not await pg.is_visible("#xtw"): fails.append("start control hidden for video")
        mx = await pg.evaluate("Number(document.getElementById('xt').max)"); print("video start slider max", mx)
        for start, want in [(0, "red"), (3.0, "blue")]:
            await pg.evaluate("""(function(st){var d=document.createElement('div');d.style.cssText='position:fixed;left:0;top:0;width:200px;height:200px;z-index:99';document.body.appendChild(d);
              window.__d=d; playFx(d,'custom',true,{src:S.fxSrc,kind:'video',vsound:false,mode:'full',zoom:100,px:50,py:50,start:st,secs:4,style:'fade'})})(%s)""" % start)
            await pg.wait_for_timeout(900)
            px = await pg.evaluate("""(function(){var v=window.__d.querySelector('video');var c=document.createElement('canvas');c.width=16;c.height=16;c.getContext('2d').drawImage(v,0,0,16,16);var x=c.getContext('2d').getImageData(8,8,1,1).data;return [x[0],x[1],x[2],v.currentTime]})()""")
            got = dom(px); print("video start", start, "->", got, "t=%.2f" % px[3])
            if got != want: fails.append("video start %s got %s" % (start, got))
            await pg.evaluate("window.__d.remove()")
        # slider drives seconds on screen
        await pg.evaluate("(function(){var t=document.getElementById('xt');t.value=2;t.dispatchEvent(new Event('input',{bubbles:true}))})()")
        s2 = await pg.input_value("#xs"); print("seconds after start=2 on a 4 s video:", s2)
        if s2 != "2": fails.append("seconds did not follow start (%s)" % s2)
        await b.close()
    print("errors", errs, "fails", fails); ok = not fails and not errs; print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
asyncio.run(main())
