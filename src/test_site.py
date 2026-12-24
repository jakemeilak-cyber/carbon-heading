import asyncio, subprocess, time, sys
from playwright.async_api import async_playwright
srv = subprocess.Popen(['python3','-m','http.server','8765','-d','/home/claude/ch/site'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
time.sleep(1)
PAGES=['flight-log-export.html','eu-ets-small-emitters-tool.html','leon-eu-ets-export.html','readiness-checklist.html','index.html','aviation.html','marine.html','guides.html','eu-ets-1000-tonne-threshold.html','eu-ets-business-aviation-compliance.html','eu-ets-superyachts.html','eu-ets-ships-under-5000-gt.html','about.html','contact.html','privacy.html','404.html','services.html']
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = await b.new_context(viewport={'width':1360,'height':900})
        outside=[]; errors=[]
        ctx.on('request', lambda r: outside.append(r.url) if not r.url.startswith('http://localhost:8765') and not r.url.startswith('data:') else None)
        for name in PAGES:
            pg = await ctx.new_page()
            pg.on('console', lambda m, n=name: errors.append((n,m.text)) if m.type=='error' else None)
            pg.on('pageerror', lambda e, n=name: errors.append((n,str(e))))
            r = await pg.goto('http://localhost:8765/'+name); await pg.wait_for_timeout(500)
            # broken internal links
            hrefs = await pg.eval_on_selector_all('a[href]','els=>els.map(e=>e.getAttribute("href"))')
            for h in hrefs:
                if h.startswith(('http','mailto','#')) : continue
                f=h.split('?')[0].split('#')[0]
                import os
                if f and not os.path.exists('/home/claude/ch/site/'+f): errors.append((name,'broken link '+h))
            h1 = await pg.eval_on_selector_all('h1','e=>e.length')
            if h1!=1: errors.append((name,f'{h1} h1'))
            ld = await pg.eval_on_selector_all('script[type="application/ld+json"]','e=>e.map(x=>{try{JSON.parse(x.textContent);return "ok"}catch(err){return err.message}})')
            if ld!=['ok']: errors.append((name,'ld '+str(ld)))
            t = await pg.title(); d = await pg.get_attribute('meta[name=description]','content')
            print(f'{name:45} title {len(t):3} desc {len(d):3}')
            await pg.screenshot(path=f'/home/claude/ch/shots/{name}.png', full_page=False)
            await pg.close()
        # aviation interactions
        pg = await ctx.new_page(); pg.on('pageerror', lambda e: errors.append(('aviation-int',str(e))))
        await pg.goto('http://localhost:8765/aviation.html'); await pg.wait_for_timeout(400)
        print('aviation sample:', await pg.text_content('#bigco2'), await pg.text_content('#vnow b'), await pg.text_content('#vprop b'))
        await pg.set_input_files('#file',__import__('os').path.join(__import__('os').path.dirname(__file__),'sample_flight_log.csv')); await pg.wait_for_timeout(500)
        print('aviation upload:', await pg.text_content('#bigco2'), await pg.text_content('#source'))
        await pg.goto('http://localhost:8765/contact.html'); await pg.wait_for_timeout(300)
        print('contact carries result:', await pg.is_visible('#c_resultwrap'), (await pg.text_content('#c_result'))[:90])
        # marine interactions
        await pg.goto('http://localhost:8765/marine.html'); await pg.wait_for_timeout(400)
        print('marine quick:', await pg.text_content('#q_big'), await pg.text_content('#q_now b'), await pg.text_content('#q_comm b'), await pg.text_content('#q_parl b'))
        await pg.fill('#q_len','22'); await pg.wait_for_timeout(100)
        print('marine 22m:', await pg.text_content('#q_parl b'))
        await pg.select_option('#q_type','general'); await pg.fill('#q_gt','2500'); await pg.wait_for_timeout(100)
        print('marine cargo 2500:', await pg.text_content('#q_comm b'))
        await pg.fill('#q_intra','95'); await pg.wait_for_timeout(100)
        print('marine over 100:', await pg.text_content('#q_sum'), await pg.text_content('#q_big'))
        await pg.click('#tab-log'); await pg.wait_for_timeout(200)
        print('marine log:', await pg.text_content('#l_all'), await pg.text_content('#l_today'), await pg.text_content('#l_comm'), await pg.text_content('#l_parl'))
        await pg.fill('#l_price','80'); await pg.wait_for_timeout(100)
        print(await pg.text_content('#l_costline'))
        await pg.screenshot(path='/home/claude/ch/shots/marine-log.png', full_page=False)
        el = await pg.query_selector('#pane-log'); await el.screenshot(path='/home/claude/ch/shots/marine-log-pane.png')
        await pg.click('#tab-quick'); el = await pg.query_selector('#pane-quick'); await pg.fill('#q_intra','55'); await pg.select_option('#q_type','yacht_private'); await pg.fill('#q_len','50'); await pg.fill('#q_gt','499'); await pg.wait_for_timeout(100); await el.screenshot(path='/home/claude/ch/shots/marine-quick-pane.png')
        # mobile
        m = await b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2)
        mp = await m.new_page(); mp.on('pageerror', lambda e: errors.append(('mobile',str(e))))
        for name in ['index.html','marine.html','aviation.html','eu-ets-superyachts.html']:
            await mp.goto('http://localhost:8765/'+name); await mp.wait_for_timeout(300)
            ow = await mp.evaluate('document.documentElement.scrollWidth')
            if ow>390: errors.append((name,f'mobile overflow {ow}'))
            await mp.screenshot(path=f'/home/claude/ch/shots/m-{name}.png', full_page=False)
        await b.close()
        print('outside requests:', outside)
        import glob as _g, re as _r
        for _f in _g.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', '**', '*.html'), recursive=True):
            for _m in set(_r.findall(r'\{[A-Z_]{3,}\}', open(_f).read())): errors.append((os.path.basename(_f), 'unfilled placeholder ' + _m))
        print('errors:', errors)
asyncio.run(main()); srv.terminate()
