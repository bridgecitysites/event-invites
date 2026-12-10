import asyncio
from playwright.async_api import async_playwright
INIT="window.__plays=[];window.__vp=[];var _P=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){window.__plays.push(this.tagName+'|muted='+this.muted+'|vol='+this.volume);return _P.call(this)};"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); errs=[]
        pg=await b.new_page(viewport={'width':1200,'height':1500}); pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.add_init_script(INIT)
        await pg.route('**/*',lambda r: r.fulfill(body=open('/tmp/qrlib/node_modules/qrcode-generator/qrcode.js').read(),content_type='application/javascript') if 'qrcode' in r.request.url else (r.fulfill(body='',content_type='text/css') if 'fonts.g' in r.request.url else r.continue_()))
        await pg.goto('file:///home/claude/scaninvite/index.html'); await pg.wait_for_timeout(400)
        for name in ['vid_audio','vid_silent']:
            await pg.set_input_files('#xpic',f'/tmp/{name}.mp4'); await pg.wait_for_timeout(1200)
            print(name,'| kind',await pg.evaluate("S.fxKind"),'| sound',await pg.evaluate("S.fxSound"),'| secs',await pg.input_value('#xs'),'| x',await pg.input_value('#x'))
            print('  info:',await pg.inner_text('.thumb:has(video) >> span'))
        await pg.set_input_files('#xpic','/tmp/vid_audio.mp4'); await pg.wait_for_timeout(1200)
        res={}
        for label,withAudio in [('video-sound',False),('replaced',True)]:
            if withAudio: await pg.set_input_files('#apic','/tmp/chime.wav'); await pg.wait_for_timeout(600)
            res[label]=await pg.evaluate("(function(){var o={f:'Sam',t:'Alex',h:'Hi',m:'m',d:'',p:'',a:'',c:'',k:'sms',x:'custom'};return buildInviteFile(o,'',{src:S.fxSrc,kind:S.fxKind,vsound:S.fxSound,mode:'full',secs:3,style:'zoomout',audio:S.audio,vol:80})})()")
            open(f'/tmp/mp4_{label}.html','w').write(res[label])
        await b.close()
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        for label in res:
            q=await b.new_page(viewport={'width':390,'height':700}); q.on('pageerror',lambda e:errs.append(label+str(e)))
            await q.add_init_script(INIT); await q.route('**/fonts.g*',lambda r:r.fulfill(body='',content_type='text/css'))
            await q.goto(f'file:///tmp/mp4_{label}.html'); await q.wait_for_timeout(250)
            await q.click('text=Open the card'); await q.wait_for_timeout(1500)
            st=await q.evaluate("(function(){var v=document.querySelector('.fxc video');return v?{t:v.currentTime,paused:v.paused,muted:v.muted,w:v.videoWidth}:null})()")
            print(label,'video state',st,'plays',await q.evaluate("window.__plays"))
            if label=='video-sound': await q.screenshot(path='/tmp/mp4_shot.png')
            await q.wait_for_timeout(4500)
            print('  sheet',await q.evaluate("document.querySelectorAll('.sheet').length"),'overlay left',await q.evaluate("document.querySelectorAll('.fxc').length")); await q.close()
        print('errs',errs); await b.close()
asyncio.run(main())
