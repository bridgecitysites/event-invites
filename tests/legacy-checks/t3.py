import asyncio,base64,cv2,numpy as np
from playwright.async_api import async_playwright
lib=open('/tmp/qrlib/node_modules/qrcode-generator/qrcode.js').read()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1200,'height':1500})
        errs=[]
        pg.on('pageerror',lambda e:errs.append('PE '+str(e)))
        pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        async def route(r):
            u=r.request.url
            if 'qrcode' in u: await r.fulfill(body=lib,content_type='application/javascript')
            elif 'fonts.g' in u: await r.fulfill(body='',content_type='text/css')
            else: await r.continue_()
        await pg.route('**/*',route)
        await pg.goto('file:///home/claude/scaninvite/index.html'); await pg.wait_for_timeout(500)
        await pg.set_input_files('#cpic','/tmp/dog.jpg'); await pg.wait_for_timeout(500)
        for s in ['rect','ship','heart','bone','ticket']:
            idx=['rect','ship','heart','bone','ticket'].index(s)
            await pg.click(f'.shp >> nth={idx}'); await pg.wait_for_timeout(400)
            d=await pg.evaluate("document.getElementById('card').toDataURL('image/png')")
            open(f'/tmp/card_{s}.png','wb').write(base64.b64decode(d.split(',')[1]))
            im=cv2.imread(f'/tmp/card_{s}.png',cv2.IMREAD_UNCHANGED)
            bg=np.full(im.shape[:2]+(3,),255,np.uint8); a=im[:,:,3:4]/255.0
            comp=(im[:,:,:3]*a+bg*(1-a)).astype(np.uint8)
            v,_,_=cv2.QRCodeDetector().detectAndDecode(comp)
            print(s,'decoded' if v else 'NOT decoded',len(v),await pg.inner_text('#status'))
        await pg.click('.shp >> nth=1'); await pg.wait_for_timeout(300)
        # invite picture + file mode
        await pg.set_input_files('#ipic','/tmp/dog.jpg'); await pg.wait_for_timeout(600)
        print('fm checked',await pg.is_checked('#fm'),await pg.input_value('#link'))
        print(await pg.inner_text('#status'))
        await pg.screenshot(path='/tmp/maker2.png',full_page=True)
        html=await pg.evaluate("buildInviteFile(read2(), S.invSrc)") if False else None
        html=await pg.evaluate("(function(){var o={f:'Sam',t:'Alex',h:'Dinner with me?',m:'Say yes.',d:'2026-12-11T19:00',p:'Patio',a:'1 Main St',c:'3065550100',k:'sms',x:'confetti'};return buildInviteFile(o,S.invSrc)})()")
        open('/tmp/invite_file.html','w').write(html); print('file kb',len(html)//1024)
        print('errs',errs)
        await b.close()
asyncio.run(main())
