import asyncio
from playwright.async_api import async_playwright
from PIL import Image
lib=open('/tmp/qrlib/node_modules/qrcode-generator/qrcode.js').read()
INIT="window.__plays=[];var _P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__plays.push((this.src||'').slice(0,20)+'|vol'+this.volume);return Promise.resolve()};"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1200,'height':1500}); errs=[]
        pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
        await pg.add_init_script(INIT)
        async def route(r):
            u=r.request.url
            if 'qrcode' in u: await r.fulfill(body=lib,content_type='application/javascript')
            elif 'fonts.g' in u: await r.fulfill(body='',content_type='text/css')
            else: await r.continue_()
        await pg.route('**/*',route)
        await pg.goto('file:///home/claude/scaninvite/index.html'); await pg.wait_for_timeout(400)
        await pg.set_input_files('#ipic','/tmp/dog.jpg'); await pg.set_input_files('#xpic','/tmp/anim.gif'); await pg.set_input_files('#apic','/tmp/chime.wav'); await pg.wait_for_timeout(900)
        print('audio kept',await pg.evaluate("S.audio.slice(0,18)"),'|',await pg.inner_text('.thumb:has(button:text("Play")) span'))
        # preview in-page: replay then open -> should call play
        await pg.click('text=Replay the opening'); await pg.click('#pv >> text=Open the card'); await pg.wait_for_timeout(500)
        print('plays in preview',await pg.evaluate("window.__plays"))
        # all styles -> build files
        styles=['zoomout','drop','pop','slide','rise','spin','flip','fade']; files={}
        for st in styles:
            files[st]=await pg.evaluate("(function(st){var o={f:'Sam',t:'Alex',h:'Dinner with me?',m:'Say yes.',d:'2026-12-11T19:00',p:'Patio',a:'',c:'',k:'sms',x:'custom'};return buildInviteFile(o,S.invSrc,{src:S.fxSrc,mode:'center',secs:4,style:st,audio:S.audio,vol:60})})('%s')"%st)
            open(f'/tmp/st_{st}.html','w').write(files[st])
        await b.close()
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        shots=[]
        for st in styles:
            q=await b.new_page(viewport={'width':390,'height':700}); q.on('pageerror',lambda e:errs.append('PE '+st+str(e)))
            await q.add_init_script(INIT); await q.route('**/fonts.g*',lambda r:r.fulfill(body='',content_type='text/css'))
            await q.goto(f'file:///tmp/st_{st}.html'); await q.wait_for_timeout(250)
            await q.click('text=Open the card'); await q.wait_for_timeout(450 if st in('drop','slide','rise') else 900)
            f=f'/tmp/s_{st}.png'; await q.screenshot(path=f); shots.append(f)
            await q.wait_for_timeout(4600)
            left=await q.evaluate("document.querySelectorAll('.fxc').length"); plays=await q.evaluate("window.__plays")
            print(st,'overlay left',left,'plays',plays); await q.close()
        ims=[Image.open(f).convert('RGB').resize((195,350)) for f in shots]
        m=Image.new('RGB',(195*8+70,350),(60,50,80)); x=0
        for i in ims: m.paste(i,(x,0)); x+=205
        m.save('/tmp/styles.png'); print('errs',errs); await b.close()
asyncio.run(main())
