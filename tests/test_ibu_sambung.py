from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.p||p.n,p.id]))")
    def add(n,g,sp='',ch='',par='',b='',d='',ex=''):
        A.keyboard.press('Escape');A.wait_for_timeout(100);A.click('#addBtn');A.wait_for_timeout(150);A.fill('#fk',n);A.select_option('#fg',g)
        if b:A.fill('#fb',b)
        if d:A.fill('#fd',d)
        if par:A.select_option('#fp',ids()[par]);A.wait_for_timeout(100)
        if sp:A.select_option('#fs',ids()[sp])
        if ex:A.select_option('#fx',ids()[ex])
        if ch:A.select_option('#fc',ids()[ch])
        A.click('#fm button[type=submit]');A.wait_for_timeout(500)
        if A.is_visible('#er') and A.inner_text('#er'):print('  ERR',n,A.inner_text('#er'))
    add('Lahmuddin','L',ch='Rindang',b='1953');add('Rini','P',sp='Lahmuddin');add('Wawan','L',par='Lahmuddin',b='1980');add('Intan','P',par='Lahmuddin',b='1982')
    add('Supriyati','P',ex='Lahmuddin',b='1958',d='2015');A.keyboard.press('Escape');A.wait_for_timeout(500)
    i=ids();R=i['Rindang']
    print('state:',A.evaluate("JSON.stringify(Object.values(P).map(p=>[p.n,p.f&&P[p.f].n,p.m&&P[p.m].n,p.s&&P[p.s].n,(p.ex||[]).map(x=>P[x].n)]))"))
    A.evaluate(f"form('{R}')");A.wait_for_timeout(200);print('fp2:',[o.inner_text() for o in A.locator('#fp2 option').all()]);A.select_option('#fp2',i['Supriyati']);A.click('#fm button[type=submit]');A.wait_for_timeout(400)
    for t in ['Supriyati','Rini','Wawan','Lahmuddin']:print(t,'|',A.evaluate(f"(r=>r.call+' | '+r.rel)(term('{R}','{i[t]}'))"))
    print('errors',errs);br.close()
