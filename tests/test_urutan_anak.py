from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.p||p.n,p.id]))")
    def add(n,g,sp='',ch='',par='',b='',d='',p2=None,auto=None):
        A.keyboard.press('Escape');A.wait_for_timeout(100);A.click('#addBtn');A.wait_for_timeout(150);A.fill('#fk',n);A.select_option('#fg',g)
        if b:A.fill('#fb',b)
        if d:A.fill('#fd',d)
        if par:A.select_option('#fp',ids()[par]);A.wait_for_timeout(100)
        if p2 is not None:A.select_option('#fp2',ids()[p2] if p2 else '')
        if sp:A.select_option('#fs',ids()[sp])
        if auto is False:A.uncheck('#fa')
        if ch:A.select_option('#fc',ids()[ch])
        A.click('#fm button[type=submit]');A.wait_for_timeout(450)
    add('Lahmuddin','L',ch='Rindang',b='1953');add('Rini','P',sp='Lahmuddin',auto=False);add('Supriyati','P',ch='Rindang',b='1958',d='2015')
    add('Indra','L',par='Rini',p2='',b='1984')
    add('Wawan','L',par='Lahmuddin',p2='Supriyati',b='1980');add('Intan','P',par='Lahmuddin',p2='Supriyati',b='1982')
    A.keyboard.press('Escape');A.get_by_text('Pohon',exact=True).click();A.wait_for_timeout(400)
    print(A.evaluate("document.querySelector('#tree').innerText.replace(/\\n/g,' / ')"));A.screenshot(path='/tmp/ord.png')
    print('errors',errs);br.close()
