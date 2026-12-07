# Navigasi gelembung: tombol kembali, ketuk area kosong, tombol kembali HP; Privasi hanya di Pengaturan
from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.p||p.n,p.id]))")
    def add(n,g,ch='',par='',b=''):
        A.keyboard.press('Escape');A.wait_for_timeout(100);A.click('#addBtn');A.wait_for_timeout(150);A.fill('#fk',n);A.select_option('#fg',g)
        if b:A.fill('#fb',b)
        if par:A.select_option('#fp',ids()[par]);A.wait_for_timeout(100)
        if ch:A.select_option('#fc',ids()[ch])
        A.click('#fm button[type=submit]');A.wait_for_timeout(450)
    add('Mbah','L',ch='Rindang',b='1950');add('Paklik','L',par='Mbah',b='1990');add('Sepupu','L',par='Paklik',b='2015')
    A.keyboard.press('Escape');A.click('#vRad');A.wait_for_timeout(500)
    crumb=lambda: A.inner_text('#crumb').replace('\n',' | ')
    print('privBtn ada:',A.locator('#privBtn').count(),'| judul awal:',crumb())
    A.click('.bback');A.wait_for_timeout(500);print('setelah tombol kembali:',crumb())
    A.click('.bback') if A.locator('.bback').count() else None;A.wait_for_timeout(500);print('kembali lagi:',crumb(),'| tombol kembali ada:',A.locator('.bback').count())
    A.locator('#rad .bu').first.click();A.wait_for_timeout(500);print('masuk:',crumb())
    A.locator('#rad .bu').first.click() if A.locator('#rad .bu').count() else None;A.wait_for_timeout(500);print('masuk lagi:',crumb())
    A.go_back();A.wait_for_timeout(600);print('tombol kembali HP:',crumb())
    box=A.locator('#rad').bounding_box();A.mouse.click(box['x']+5,box['y']+5);A.wait_for_timeout(600);print('ketuk area kosong:',crumb())
    A.click('#setBtn');A.wait_for_timeout(200);print('Privasi di Pengaturan:',A.locator('#setPriv').count())
    A.keyboard.press('Escape');A.screenshot(path='/tmp/nav.png')
    print('errors',errs);br.close()
