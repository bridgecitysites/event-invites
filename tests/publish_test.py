"""End-to-end test of the Publish button with a fake GitHub API.
Serves a copy of the app on localhost, fakes api.github.com (writes the file into the served folder),
then checks: token sent as a bearer header only, commit message and file name hold no personal text, the committed file is locked,
the maker reports Ready after polling, and the live address opens with the card's code. Also checks 401 and 422 messages."""
import asyncio, base64, json, pathlib, shutil, sys, tempfile, threading, http.server, functools
from playwright.async_api import async_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
TOKEN = "github_pat_TESTTOKEN1234567890"
SECRET = ["Alex", "Sam", "The Cabin", "1 Main St", "555-0100", "Dinner with me"]
async def main():
    tmp = pathlib.Path(tempfile.mkdtemp()); shutil.copy(ROOT / "index.html", tmp); shutil.copytree(ROOT / "vendor", tmp / "vendor"); (tmp / "invites").mkdir()
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(tmp))
    h.log_message = lambda *a, **k: None
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:%d/" % port; fails = []; seen = {}; errs = []; mode = {"v": "ok"}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1200, "height": 1600}); pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        async def api(route):
            req = route.request; seen["auth"] = req.headers.get("authorization"); seen["url"] = req.url
            if mode["v"] == "401": return await route.fulfill(status=401, body="{}", headers={"access-control-allow-origin": "*"})
            if mode["v"] == "422": return await route.fulfill(status=422, body="{}", headers={"access-control-allow-origin": "*"})
            if req.method == "OPTIONS": return await route.fulfill(status=204, headers={"access-control-allow-origin": "*", "access-control-allow-headers": "*", "access-control-allow-methods": "*"})
            name = req.url.split("/")[-1]; cors = {"access-control-allow-origin": "*"}
            if req.method == "GET":
                seen["gets"] = seen.get("gets", 0) + 1
                if (tmp / "invites" / name).exists(): return await route.fulfill(status=200, body=json.dumps({"sha": "sha-" + name}), headers=cors)
                return await route.fulfill(status=404, body="{}", headers=cors)
            body = json.loads(req.post_data); seen["msg"] = body["message"]; seen["sha"] = body.get("sha")
            if (tmp / "invites" / name).exists() and body.get("sha") != "sha-" + name: return await route.fulfill(status=422, body="{}", headers=cors)
            data = base64.b64decode(body["content"]); (tmp / "invites" / name).write_bytes(data); seen["file"] = data.decode()
            await route.fulfill(status=201, body="{}", headers=cors)
        await pg.route("https://api.github.com/**", api)
        await pg.goto(base + "index.html"); await pg.wait_for_timeout(500)
        for k, v in [("f", "Sam"), ("t", "Alex"), ("h", "Dinner with me?"), ("p", "The Cabin"), ("a", "1 Main St"), ("c", "555-0100")]: await pg.fill("#" + k, v)
        await pg.click("role=tab[name=\"5 Publish\"]")
        await pg.fill("#base", base + "invites/"); await pg.fill("#gt", TOKEN); await pg.fill("#gr", "me/repo")
        key = await pg.evaluate("S.key"); fn = await pg.input_value("#fn")
        # 401
        mode["v"] = "401"; await pg.click("text=Publish the invitation"); await pg.wait_for_timeout(800)
        if "token" not in (await pg.inner_text("#pst")).lower(): fails.append("401 message")
        mode["v"] = "422"; await pg.click("text=Publish the invitation"); await pg.wait_for_timeout(800)
        if "already" not in (await pg.inner_text("#pst")): fails.append("422 message")
        mode["v"] = "ok"; await pg.click("text=Publish the invitation")
        await pg.wait_for_function("document.getElementById('pst').textContent.indexOf('Ready')===0", timeout=30000)
        if seen.get("auth") != "Bearer " + TOKEN: fails.append("auth header")
        if seen["url"] != "https://api.github.com/repos/me/repo/contents/invites/" + fn: fails.append("api url " + seen["url"])
        if seen["msg"] != "invite: add " + fn: fails.append("commit message")
        leak = [w for w in SECRET if w in seen["file"] or w in seen["msg"] or w in fn]
        if leak or TOKEN in seen["file"]: fails.append("leak %s" % leak)
        q = await b.new_page(viewport={"width": 390, "height": 700}); q.on("pageerror", lambda e: errs.append(str(e)))
        await q.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await q.goto(base + "invites/" + fn + "#k" + key); await q.wait_for_timeout(500); await q.click("text=Open the card"); await q.wait_for_timeout(2500)
        if "Dinner with me" not in await q.inner_text("body"): fails.append("live file did not open with code")
        link = await pg.get_attribute("#pst + a", "href")
        if not link or not link.endswith("#k" + key): fails.append("live link")
        # ---- reuse: a fresh page (new random code) takes the printed card's address, then replaces the published file ----
        old_file = (tmp / "invites" / fn).read_text()
        r2 = await b.new_page(viewport={"width": 1200, "height": 1600}); r2.on("pageerror", lambda e: errs.append(str(e)))
        await r2.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css")); await r2.route("https://api.github.com/**", api)
        await r2.goto(base + "index.html"); await r2.wait_for_timeout(500)
        for k, v in [("f", "Sam"), ("t", "Alex"), ("h", "Moved to Friday?"), ("p", "The Cabin")]: await r2.fill("#" + k, v)
        await r2.click("role=tab[name=\"5 Publish\"]")
        await r2.fill("#base", base + "invites/"); await r2.fill("#gt", TOKEN); await r2.fill("#gr", "me/repo")
        if await r2.evaluate("S.key") == key: fails.append("fresh page reused a key by itself")
        await r2.fill("#reuse", "garbage"); await r2.click("text=Use this code")
        if "does not look" not in await r2.inner_text("#reuse-st"): fails.append("bad address not rejected")
        await r2.fill("#reuse", base + "invites/" + fn + "#k" + key); await r2.click("text=Use this code")
        if await r2.evaluate("S.key") != key or await r2.input_value("#fn") != fn: fails.append("reuse did not set code and name")
        printed = await r2.evaluate("document.querySelector('#card canvas') ? 1 : 0")
        # without the tick: 422 message points to the tick
        await r2.uncheck("#rep"); await r2.click("text=Publish the invitation"); await r2.wait_for_timeout(800)
        pt = await r2.inner_text("#pst")
        if "Replace the page file" not in pt: fails.append("422 hint about replace: " + pt)
        await r2.check("#rep"); await r2.click("text=Publish the invitation")
        await r2.wait_for_function("document.getElementById('pst').textContent.indexOf('Ready')===0", timeout=30000)
        if seen.get("sha") != "sha-" + fn: fails.append("sha not sent")
        if seen["msg"] != "invite: update " + fn: fails.append("update message " + seen["msg"])
        if (tmp / "invites" / fn).read_text() == old_file: fails.append("file was not replaced")
        q2 = await b.new_page(viewport={"width": 390, "height": 700}); q2.on("pageerror", lambda e: errs.append(str(e)))
        await q2.route("**/fonts.g*", lambda r: r.fulfill(body="", content_type="text/css"))
        await q2.goto(base + "invites/" + fn + "#k" + key); await q2.wait_for_timeout(500); await q2.click("text=Open the card"); await q2.wait_for_timeout(2500)
        t2 = await q2.inner_text("body")
        if "Moved to Friday" not in t2 or "Dinner with me" in t2: fails.append("old printed code did not open the new details")
        await b.close()
    srv.shutdown(); shutil.rmtree(tmp)
    print("errors", errs, "fails", fails); ok = not fails and not errs; print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
asyncio.run(main())
