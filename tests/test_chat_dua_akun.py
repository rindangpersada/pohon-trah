from playwright.sync_api import sync_playwright
B='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})//NOGIS")
    errs=[]
    A=ctx.new_page();A.on('pageerror',lambda e:errs.append('A:'+str(e)))
    A.goto(B+'rindangp@gmail.com');A.wait_for_timeout(500);print('A gate:',A.inner_text('#gateC')[:60].replace('\n',' '));A.screenshot(path='/tmp/r0.png')
    A.click('#gLogin');A.wait_for_timeout(300);print('A claim:',A.inner_text('#gateC')[:120].replace('\n',' '))
    A.click('#gAddMe');A.wait_for_timeout(200)
    A.fill('#fn','Andi Wibowo');A.fill('#fk','Andi');A.fill('#fb','1985');A.click('#fm button[type=submit]');A.wait_for_timeout(800)
    print('A after claim gate hidden:',A.is_hidden('#gateV'),'| st:',A.inner_text('#st'))
    # add wife & parents-in-law
    def add(n,g,b,par='',sp='',nick=''):
        A.keyboard.press('Escape');A.wait_for_timeout(100);A.click('#addBtn');A.wait_for_timeout(150);A.fill('#fn',n);A.select_option('#fg',g);A.fill('#fb',str(b))
        if nick:A.fill('#fk',nick)
        if sp:A.select_option('#fs',sp)
        if par:A.select_option('#fp',par)
        A.click('#fm button[type=submit]');A.wait_for_timeout(400)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.n,p.id]))")
    add('Sari Lestari','P',1987,sp=ids()['Andi Wibowo'],nick='Sari')
    add('Darmo','L',1955);  # error expected? needs link
    print('err for unlinked:',A.inner_text('#er') if A.locator('#er').count() else None)
    A.keyboard.press('Escape')
    print('people:',list(ids().keys()))
    # B logs in
    Bp=ctx.new_page();Bp.on('pageerror',lambda e:errs.append('B:'+str(e)))
    Bp.goto(B+'almunakusuma.astuti@gmail.com');Bp.wait_for_timeout(400);Bp.click('#gLogin');Bp.wait_for_timeout(300)
    print('B claim list:',Bp.inner_text('#gateC')[:140].replace('\n',' | '))
    Bp.click('[data-claim="%s"]'%ids()['Sari Lestari']);Bp.wait_for_timeout(600)
    print('B ego:',Bp.evaluate("document.querySelector('#ego').selectedOptions[0].textContent"),'| A sees Sari status:',A.evaluate("vs(Object.values(P).find(p=>p.p==='Sari').id)"))
    # A sends DM to Sari
    sid=ids()['Sari Lestari']
    aid=ids()['Andi Wibowo'];A.evaluate("openChat('d:%s')"%'~'.join(sorted([aid,sid])));A.fill('#sendI','Dik, nanti malam makan di luar ya.');A.press('#sendI','Enter');A.wait_for_timeout(500)
    print('A msgs:',A.locator('.msg').count())
    Bp.wait_for_timeout(500);print('B strip:',[x.inner_text().replace('\n',' ') for x in Bp.locator('#strip .ch').all()])
    Bp.click('#strip [data-chat^="d:"]');Bp.wait_for_timeout(300);print('B chat:',Bp.inner_text('#msgs'))
    Bp.fill('#sendI','Siap, Mas.');Bp.press('#sendI','Enter');Bp.wait_for_timeout(600)
    print('A live chat now:',A.inner_text('#msgs').replace('\n',' / '))
    Bp.keyboard.press('Escape');Bp.wait_for_timeout(300);print('B strip after read:',[x.inner_text().replace('\n',' ') for x in Bp.locator('#strip .ch').all()])
    Bp.screenshot(path='/tmp/r1.png')
    # Ketuk kartu di Pohon langsung membuka chat; kartu sendiri membuka detail
    A.keyboard.press('Escape');A.wait_for_timeout(200);A.click('#vTree');A.wait_for_timeout(300)
    A.click('#tree .nd[data-id="%s"]'%sid);A.wait_for_timeout(300);print('pohon->chat:',A.locator('#msgs').count()==1)
    A.keyboard.press('Escape');A.wait_for_timeout(200);A.click('#tree .nd[data-id="%s"]'%aid);A.wait_for_timeout(300);print('pohon diri sendiri->detail:',A.locator('#msgs').count()==0 and A.is_visible('#shb'))
    A.keyboard.press('Escape');A.wait_for_timeout(200);print('tuas Terdekat tersembunyi:',not A.is_visible('#fNear'))
    A.click('#setBtn');A.wait_for_timeout(200);A.check('input[name=sfoc][value=all]');A.wait_for_timeout(300);print('pengaturan Semua tersimpan:',A.evaluate("localStorage.getItem('pt-focus')"))
    A.keyboard.press('Escape');A.reload();A.wait_for_timeout(1200);A.click('#setBtn');A.wait_for_timeout(200);print('setelah muat ulang pilihan Semua tetap:',A.is_checked('input[name=sfoc][value=all]'))
    A.keyboard.press('Escape');A.evaluate("localStorage.setItem(Object.keys(localStorage).find(k=>k.endsWith('-ego'))||'x-ego','%s')"%sid);A.reload();A.wait_for_timeout(1200)
    print('lihat sebagai tersembunyi:',not A.is_visible('#ego'),'| tetap diri sendiri:',A.evaluate("document.querySelector('#ego').value")==aid)
    print('errors',errs);br.close()
