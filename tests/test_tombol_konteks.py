from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    A.keyboard.press('Escape');A.wait_for_timeout(200)
    print('fam ctx btn:',A.is_visible('#editBtn'),A.inner_text('#editBtn'));A.evaluate("orgMgr()");A.wait_for_timeout(200);A.fill('#on','Perum BULOG Kantor Cabang Semarang');A.fill('#or','Pemimpin Cabang');A.click('#ofRoot button[type=submit]');A.wait_for_timeout(400)
    def unit(parent_name,name,role):
        A.evaluate("orgMgr()");A.wait_for_timeout(150);A.locator('.om-u',has_text=parent_name).first.locator('[data-osub]').click();A.wait_for_timeout(150);A.fill('#on',name);A.fill('#or',role);A.click('#ofUnit button[type=submit]');A.wait_for_timeout(300)
    def person(unit_name,nick,g='L',lead=False):
        A.evaluate("orgMgr()");A.wait_for_timeout(150);A.locator('.om-u',has_text=unit_name).last.locator('[data-oadd]').click();A.wait_for_timeout(150)
        A.fill('#ok',nick);A.select_option('#og',g)
        if lead:A.check('#olead')
        A.click('#ofPer button[type=submit]');A.wait_for_timeout(300)
    unit('Perum BULOG','Administrasi dan Keuangan','Assistant Manager Administrasi dan Keuangan')
    unit('Perum BULOG','Pengadaan','Assistant Manager Pengadaan')
    person('Perum BULOG','Yudha',lead=True);person('Administrasi dan Keuangan','Dian','P',lead=True);person('Administrasi dan Keuangan','Rindang');person('Administrasi dan Keuangan','Sari','P');person('Pengadaan','Radit',lead=True)
    A.keyboard.press('Escape');A.click('#vTree');A.wait_for_timeout(200);A.click('#cmOrg');A.wait_for_timeout(400);A.screenshot(path='/tmp/o4a.png')
    A.evaluate("orgMgr()");A.wait_for_timeout(200);A.locator('[data-oper]',has_text='Rindang').click();A.wait_for_timeout(200);A.check('#oisme');A.click('#ofPer button[type=submit]');A.wait_for_timeout(400);A.keyboard.press('Escape');A.wait_for_timeout(300)
    A.screenshot(path='/tmp/o4b.png',full_page=True)
    print(A.evaluate("[...document.querySelectorAll('#tree .nd')].map(n=>n.querySelector('b').textContent+'='+(n.querySelector('.tag')||{}).textContent).join(', ')"))
    print('org tree btn:',A.is_visible('#editBtn'),A.inner_text('#editBtn'))
    A.click('#cmKel');A.wait_for_timeout(200);print('family tree btn:',A.is_visible('#editBtn'))
    A.click('#vRad');A.wait_for_timeout(300);A.locator('#crumb >> text=Semua').click() if A.locator('#crumb >> text=Semua').count() else None;A.wait_for_timeout(300);print('bubble top btn:',A.is_visible('#editBtn'))
    A.get_by_text('Ke tim saya').click();A.wait_for_timeout(400);print('bubble team btn:',A.is_visible('#editBtn'))
    print('errors',errs);br.close()
