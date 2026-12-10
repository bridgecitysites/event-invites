import asyncio,base64,cv2,numpy as np
from playwright.async_api import async_playwright
from PIL import Image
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
        tiles=[]
        for i,s in enumerate(['rect','ship','heart','bone','ticket']):
            await pg.click(f'.shp >> nth={i}'); await pg.wait_for_timeout(350)
            d=await pg.evaluate("document.getElementById('card').toDataURL('image/png')")
            f=f'/tmp/card_{s}.png'; open(f,'wb').write(base64.b64decode(d.split(',')[1]))
            im=cv2.imread(f,cv2.IMREAD_UNCHANGED); bg=np.full(im.shape[:2]+(3,),255,np.uint8); a=im[:,:,3:4]/255.0
            comp=(im[:,:,:3]*a+bg*(1-a)).astype(np.uint8)
            v,_,_=cv2.QRCodeDetector().detectAndDecode(comp)
            print(s,'decoded' if v else 'NOT',v[-30:],'|',(await pg.inner_text('#status'))[:60])
            tiles.append(Image.open(f).convert('RGBA'))
        # mosaic
        H=500; ims=[t.resize((int(t.width*H/t.height),H)) for t in tiles]
        W=sum(i.width for i in ims)+10*len(ims); m=Image.new('RGBA',(W,H),(60,50,80,255)); x=0
        for i in ims: m.paste(i,(x,0),i); x+=i.width+10
        m.convert('RGB').save('/tmp/mosaic.png')
        print('errs',errs)
        await b.close()
asyncio.run(main())
