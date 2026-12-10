import asyncio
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
        await pg.set_input_files('#cpic','/tmp/anim.gif'); await pg.set_input_files('#ipic','/tmp/dog.jpg'); await pg.set_input_files('#xpic','/tmp/anim.gif'); await pg.wait_for_timeout(700)
        print('S.invSrc gif?',await pg.evaluate("S.invSrc.slice(0,22)"),'| fxSrc',await pg.evaluate("S.fxSrc.slice(0,22)"),'| x=',await pg.input_value('#x'))
        await pg.set_input_files('#ipic','/tmp/anim.gif'); await pg.wait_for_timeout(500)
        print('inv now',await pg.evaluate("S.invSrc.slice(0,22)"), await pg.inner_text('#status'))
        await pg.set_input_files('#ipic','/tmp/dog.jpg'); await pg.wait_for_timeout(500)
        html=await pg.evaluate("(function(){var o={f:'Sam',t:'Alex',h:'Dinner with me?',m:'I couldn\\'t send just flowers. Say yes and I\\'ll book the table.',d:'2026-12-11T19:00',p:'Patio',a:'1 Main St',c:'3065550100',k:'sms',x:'custom'};return buildInviteFile(o,S.invSrc,{src:S.fxSrc,mode:'center',secs:4})})()")
        open('/tmp/inv_custom.html','w').write(html)
        for mode in ['center']:
            pg2=await b.new_page(viewport={'width':390,'height':800})
            pg2.on('pageerror',lambda e:errs.append('PE2 '+str(e)))
            await pg2.route('**/fonts.g*',lambda r:r.fulfill(body='',content_type='text/css'))
            await pg2.goto('file:///tmp/inv_custom.html'); await pg2.wait_for_timeout(300)
            await pg2.click('text=Open the card'); await pg2.wait_for_timeout(1200)
            await pg2.screenshot(path='/tmp/c_anim.png')
            print('overlay present',await pg2.evaluate("document.querySelectorAll('.fxc').length"))
            await pg2.wait_for_timeout(4200)
            print('overlay after',await pg2.evaluate("document.querySelectorAll('.fxc').length"))
            await pg2.screenshot(path='/tmp/c_after.png')
        print('errs',errs); await b.close()
asyncio.run(main())
