from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    A.keyboard.press('Escape');A.wait_for_timeout(200)
    A.click('#orgBtn');A.wait_for_timeout(200);A.fill('#on','Perum BULOG Kantor Cabang Semarang');A.fill('#or','Pemimpin Cabang');A.click('#ofRoot button[type=submit]');A.wait_for_timeout(400)
    def unit(parent_name,name,role):
        A.locator('.om-u',has_text=parent_name).first.locator('[data-osub]').click();A.wait_for_timeout(150);A.fill('#on',name);A.fill('#or',role);A.click('#ofUnit button[type=submit]');A.wait_for_timeout(300)
    def person(unit_name,nick,g='L',lead=False):
        A.locator('.om-u',has_text=unit_name).last.locator('[data-oadd]').click();A.wait_for_timeout(150)
        A.fill('#ok',nick);A.select_option('#og',g)
        if lead:A.check('#olead')
        A.click('#ofPer button[type=submit]');A.wait_for_timeout(300)
    unit('Perum BULOG','Administrasi dan Keuangan','Assistant Manager Administrasi dan Keuangan')
    unit('Perum BULOG','Pengadaan','Assistant Manager Pengadaan')
    person('Perum BULOG','Yudha',lead=True);person('Administrasi dan Keuangan','Dian','P',lead=True);person('Administrasi dan Keuangan','Rindang');person('Administrasi dan Keuangan','Sari','P');person('Pengadaan','Radit',lead=True)
    A.keyboard.press('Escape');A.click('#vTree');A.wait_for_timeout(200);A.click('#cmOrg');A.wait_for_timeout(400);A.screenshot(path='/tmp/o4a.png')
    A.click('#orgBtn');A.wait_for_timeout(200);A.locator('[data-oper]',has_text='Rindang').click();A.wait_for_timeout(200);A.check('#oisme');A.click('#ofPer button[type=submit]');A.wait_for_timeout(400);A.keyboard.press('Escape');A.wait_for_timeout(300)
    A.screenshot(path='/tmp/o4b.png',full_page=True)
    print(A.evaluate("[...document.querySelectorAll('#tree .nd')].map(n=>n.querySelector('b').textContent+'='+(n.querySelector('.tag')||{}).textContent).join(', ')"))
    print('select on tree:',A.locator('#tree #oeg').count())
    A.click('#orgBtn');A.wait_for_timeout(200);A.select_option('#oeg',label='Radit · Assistant Manager Pengadaan');A.wait_for_timeout(400)
    print('sheet open:',A.is_visible('#shb h3'));print(A.inner_text('#tree .ovw'));print(A.evaluate("[...document.querySelectorAll('#tree .nd')].map(n=>n.querySelector('b').textContent+'='+(n.querySelector('.tag')||{}).textContent).join(', ')"))
    A.click('[data-ovback]');A.wait_for_timeout(300);print('back:',A.locator('#tree .ovw').count(),A.evaluate("[...document.querySelectorAll('#tree .nd')].map(n=>n.querySelector('b').textContent+'='+(n.querySelector('.tag')||{}).textContent).join(', ')"))
    print('errors',errs);br.close()
