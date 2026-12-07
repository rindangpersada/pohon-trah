from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})//NOGIS")
    errs=[]
    def page(email):
        pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(email+':'+str(e)));pg.goto(U+email);pg.wait_for_timeout(500);return pg
    A=page('rindangp@gmail.com');A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.fill('#fb','1985');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.n,p.id]))")
    def add(n,g,sp='',ch='',par='',b=''):
        A.keyboard.press('Escape');A.wait_for_timeout(100);A.click('#addBtn');A.wait_for_timeout(150);A.fill('#fk',n);A.select_option('#fg',g)
        if b:A.fill('#fb',b)
        if sp:A.select_option('#fs',ids()[sp])
        if ch:A.select_option('#fc',ids()[ch])
        if par:A.select_option('#fp',ids()[par])
        A.click('#fm button[type=submit]');A.wait_for_timeout(400)
    add('Almuna','P',sp='Rindang',b='1988');add('Thoyib','L',ch='Almuna');A.keyboard.press('Escape')
    C=page('almunakusuma.astuti@gmail.com');C.click('#gLogin');C.wait_for_timeout(400);C.click('[data-claim="%s"]'%ids()['Almuna']);C.wait_for_timeout(600)
    B=page('triyanto.sg@gmail.com');B.click('#gLogin');B.wait_for_timeout(600);print('B gate:',B.inner_text('#gateC')[:90].replace('\n',' | '))
    B.select_option('#rqRel','anak');B.select_option('#rqA',ids()['Thoyib']);B.fill('#rqK','Triyanto');B.fill('#rqB','1980');B.click('#rqF button[type=submit]');B.wait_for_timeout(500)
    print('B waiting:',B.inner_text('#gateC')[:160].replace('\n',' | '));B.screenshot(path='/tmp/s_wait.png')
    A.wait_for_timeout(300);print('A strip:',[x.inner_text().replace('\n',' ') for x in A.locator('#strip .ch').all()])
    A.click('#verBtn');A.wait_for_timeout(200);print('A list:',A.inner_text('#shb')[:220].replace('\n',' | '));A.screenshot(path='/tmp/s_list.png')
    A.click('[data-ry]');A.wait_for_timeout(600);print('after A yes, B:',B.inner_text('#gateC')[:120].replace('\n',' | '))
    for _ in range(30):
        if C.locator('#verBtn').count():break
        C.wait_for_timeout(200)
    C.click('#verBtn');C.wait_for_timeout(300)
    for _ in range(20):
        if C.locator('[data-ry]').count():break
        C.wait_for_timeout(200)
    for _ in range(4):
        if not C.locator('[data-ry]:not([disabled])').count():break
        C.locator('[data-ry]:not([disabled])').first.click();C.wait_for_timeout(1500)
    C.wait_for_timeout(1500)
    for _ in range(40):
        if B.is_hidden('#gateV'):break
        B.wait_for_timeout(200)
    if not B.is_hidden('#gateV'):B.reload();B.wait_for_timeout(2000)
    print('B (anggota biasa) bergabung:',B.is_hidden('#gateV'))
    i=ids();tid=i['Thoyib']
    def masuk_edit(X):
        X.keyboard.press('Escape');X.click('#setBtn');X.wait_for_timeout(200);X.click('#setEdit');X.wait_for_timeout(300)
    B.click('#vTree');B.wait_for_timeout(300);masuk_edit(B)
    print('B petunjuk:',B.inner_text('#edHint'))
    B.click('#tree .nd[data-id="%s"]'%tid,force=True);B.wait_for_timeout(300);B.click('#shb [data-ed]');B.wait_for_timeout(300);B.fill('#fb','1955');B.click('#fm button[type=submit]');B.wait_for_timeout(800)
    print('B lembar:',B.inner_text('#shb h3') if B.is_visible('#shb h3') else '-','| data Thoyib di B tetap:',B.evaluate("P['%s'].b"%tid),'| di A tetap:',A.evaluate("P['%s'].b"%tid))
    B.keyboard.press('Escape');A.wait_for_timeout(600)
    print('A strip:',[x.inner_text().replace('\n',' ') for x in A.locator('#strip .ch').all()])
    A.keyboard.press('Escape');A.click('#propBtn');A.wait_for_timeout(300);print('A daftar usulan:',A.inner_text('#shb')[:260].replace('\n',' | '))
    A.click('[data-pv$=":1"]');A.wait_for_timeout(1200)
    print('setelah A setuju -> A:',A.evaluate("P['%s'].b"%tid),'| B:',B.evaluate("P['%s'].b"%tid))
    # B tambah anak lewat mode edit -> usulan -> C (pengurus) tolak
    bid=B.evaluate("document.querySelector('#ego').value");B.click('#tree .nd[data-id="%s"]'%bid,force=True);B.wait_for_timeout(300)
    B.click('#shb [data-eadd^="anak:"]');B.wait_for_timeout(300);B.fill('#fk','Cucu');B.click('#fm button[type=submit]');B.wait_for_timeout(800)
    print('B tambah anak -> usulan, belum ada di pohon:',not B.evaluate("Object.values(P).some(p=>p.n==='Cucu')"));B.keyboard.press('Escape')
    C.wait_for_timeout(600);C.keyboard.press('Escape');C.click('#propBtn');C.wait_for_timeout(300);C.click('[data-pv$=":0"]');C.wait_for_timeout(900)
    print('setelah C tolak, Cucu tidak ada:',not A.evaluate("Object.values(P).some(p=>p.n==='Cucu')"))
    # riwayat & urungkan oleh pengurus
    A.keyboard.press('Escape');A.click('#setBtn');A.wait_for_timeout(200);A.click('#setHist');A.wait_for_timeout(300)
    print('riwayat:',A.inner_text('#shb')[:300].replace('\n',' | '))
    A.locator('[data-hu]').first.click();A.wait_for_timeout(1200)
    print('setelah urungkan -> A:',A.evaluate("P['%s'].b"%tid),'| B:',B.evaluate("P['%s'].b"%tid))
    B.keyboard.press('Escape');B.click('#setBtn');B.wait_for_timeout(200);B.click('#setHist');B.wait_for_timeout(300);print('B tidak bisa urungkan:',B.locator('[data-hu]').count()==0)
    print('errors',errs);br.close()
