import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1200,'height':1500}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.route('**/*',lambda r: r.fulfill(body=open('/tmp/qrlib/node_modules/qrcode-generator/qrcode.js').read(),content_type='application/javascript') if 'qrcode' in r.request.url else (r.fulfill(body='',content_type='text/css') if 'fonts.g' in r.request.url else r.continue_()))
        await pg.goto('file:///home/claude/scaninvite/index.html'); await pg.wait_for_timeout(400)
        await pg.set_input_files('#xpic','/tmp/anim.gif'); await pg.wait_for_timeout(500)
        html=await pg.evaluate("buildInviteFile({f:'Sam',t:'Alex',h:'Hi',m:'m',d:'',p:'',a:'',c:'',k:'sms',x:'custom'},'',{src:S.fxSrc,mode:'center',secs:4,style:'zoomout'})")
        open('/tmp/hold.html','w').write(html)
        q=await b.new_page(viewport={'width':390,'height':700}); await q.route('**/fonts.g*',lambda r:r.fulfill(body='',content_type='text/css'))
        await q.goto('file:///tmp/hold.html'); await q.click('text=Open the card')
        await q.wait_for_timeout(1500); print('sheet at 1.5s',await q.evaluate("document.querySelectorAll('.sheet').length"),'overlay',await q.evaluate("document.querySelectorAll('.fxc').length"))
        await q.wait_for_timeout(2600); print('sheet at 4.1s',await q.evaluate("document.querySelectorAll('.sheet').length"))
        await q.wait_for_timeout(1500); print('overlay at 5.6s',await q.evaluate("document.querySelectorAll('.fxc').length"),errs); await b.close()
asyncio.run(main())
