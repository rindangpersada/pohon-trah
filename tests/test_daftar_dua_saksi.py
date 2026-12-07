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
    print('B gate hidden:',B.is_hidden('#gateV'),'| B ego:',B.evaluate("document.querySelector('#ego').selectedOptions[0]?.textContent"))
    i=ids();print('B sees Thoyib:',B.evaluate("term(document.querySelector('#ego').value,'%s').call"%i['Thoyib']),'| B sees Almuna:',B.evaluate("term(document.querySelector('#ego').value,'%s').call"%i['Almuna']),'| A sees Triyanto:',A.evaluate("term(document.querySelector('#ego').value,'%s').call"%ids()['Triyanto']))
    print('errors',errs);br.close()
