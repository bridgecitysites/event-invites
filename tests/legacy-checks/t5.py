import asyncio,base64
from playwright.async_api import async_playwright
lib=open('/tmp/qrlib/node_modules/qrcode-generator/qrcode.js').read()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1200,'height':1500})
        errs=[]
        pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
        async def route(r):
            u=r.request.url
            if 'qrcode' in u: await r.fulfill(body=lib,content_type='application/javascript')
            elif 'fonts.g' in u: await r.fulfill(body='',content_type='text/css')
            else: await r.continue_()
        await pg.route('**/*',route)
        await pg.goto('file:///home/claude/scaninvite/index.html'); await pg.wait_for_timeout(500)
        await pg.set_input_files('#cpic','/tmp/dog.jpg'); await pg.set_input_files('#ipic','/tmp/dog.jpg'); await pg.wait_for_timeout(600)
        await pg.click('.shp >> nth=1'); await pg.wait_for_timeout(400)
        d=await pg.evaluate("document.getElementById('card').toDataURL('image/png')"); open('/tmp/ship.png','wb').write(base64.b64decode(d.split(',')[1]))
        html={}
        for fx in ['fireworks','confetti','coins','curtains']:
            html[fx]=await pg.evaluate("(function(fx){var o={f:'Sam',t:'Alex',h:'Dinner with me?',m:'I couldn\\'t send just flowers. Say yes and I\\'ll book the table.',d:'2026-12-11T19:00',p:'Patio',a:'1 Main St',c:'3065550100',k:'sms',x:fx};return buildInviteFile(o,S.invSrc)})('%s')"%fx)
            open(f'/tmp/inv_{fx}.html','w').write(html[fx])
        await b.close()
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for fx,wait in [('fireworks',2300),('confetti',1100),('coins',1800),('curtains',1700)]:
            pg=await b.new_page(viewport={'width':390,'height':800})
            pg.on('pageerror',lambda e:errs.append('PE '+fx+str(e)))
            await pg.route('**/fonts.g*',lambda r:r.fulfill(body='',content_type='text/css'))
            await pg.goto(f'file:///tmp/inv_{fx}.html'); await pg.wait_for_timeout(300)
            if fx=='fireworks': await pg.screenshot(path='/tmp/inv_sealed.png')
            await pg.click('text=Open the card'); await pg.wait_for_timeout(wait)
            await pg.screenshot(path=f'/tmp/fx_{fx}.png')
            await pg.wait_for_timeout(6000)
            if fx=='fireworks': await pg.screenshot(path='/tmp/inv_open.png'); print('canvas left',await pg.evaluate("document.querySelectorAll('canvas.fx').length"))
            await pg.close()
        print('errs',errs)
        await b.close()
asyncio.run(main())
