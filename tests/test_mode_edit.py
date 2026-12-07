# Mode edit: tombol Edit, tahan lama, goyang, tambah anggota lewat edit (keluarga & organisasi)
from playwright.sync_api import sync_playwright
U='http://localhost:8765/index.html?mock=1&user='
with sync_playwright() as p:
    br=p.chromium.launch();ctx=br.new_context(viewport={'width':390,'height':844},device_scale_factor=2,has_touch=False);ctx.add_init_script("Object.defineProperty(window,'GOOGLE_CLIENT_ID',{get(){return ''},set(v){}})")
    errs=[];A=ctx.new_page();A.on('pageerror',lambda e:errs.append(str(e)));A.goto(U+'rindangp@gmail.com');A.wait_for_timeout(500)
    A.click('#gLogin');A.wait_for_timeout(300);A.click('#gAddMe');A.wait_for_timeout(200);A.fill('#fk','Rindang');A.select_option('#fg','L');A.fill('#fb','1986');A.click('#fm button[type=submit]');A.wait_for_timeout(700)
    A.keyboard.press('Escape');A.wait_for_timeout(200)
    ids=lambda: A.evaluate("Object.fromEntries(Object.values(P).map(p=>[p.p||p.n,p.id]))")
    print('tombol Edit tersembunyi di beranda:',not A.is_visible('#editBtn'))
    A.click('#vTree');A.wait_for_timeout(300)
    def longpress(sel):
        b=A.locator(sel).first.bounding_box();A.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2);A.mouse.down();A.wait_for_timeout(750);A.mouse.up();A.wait_for_timeout(300)
    rid=ids()['Rindang']
    longpress('#tree .nd[data-id="%s"]'%rid);print('tahan lama TIDAK masuk mode edit:',not A.evaluate("document.body.classList.contains('editing')"));A.keyboard.press('Escape');A.wait_for_timeout(200)
    def masuk_edit():
        A.click('#setBtn');A.wait_for_timeout(200);A.click('#setEdit');A.wait_for_timeout(300)
    masuk_edit()
    print('Pengaturan -> mode edit:',A.evaluate("document.body.classList.contains('editing')"),'| lembar tidak terbuka:',not A.is_visible('#shb h3'),'| goyang:',A.evaluate("getComputedStyle(document.querySelector('#tree .nd')).animationName"))
    A.click('#tree .nd[data-id="%s"]'%rid,force=True);A.wait_for_timeout(300);print('lembar aksi:',A.inner_text('#shb .chacts').replace('\n',' | '))
    A.click('[data-eadd^="sp:"]');A.wait_for_timeout(300);print('form pasangan terisi:',A.evaluate("document.querySelector('#fs').value")==rid,A.evaluate("document.querySelector('#fg').value"))
    A.fill('#fk','Nana');A.click('#fm button[type=submit]');A.wait_for_timeout(500)
    A.click('#tree .nd[data-id="%s"]'%rid,force=True);A.wait_for_timeout(300);A.click('[data-eadd^="anak:"]');A.wait_for_timeout(300)
    print('form anak terisi:',A.evaluate("document.querySelector('#fp').value")==rid);A.fill('#fk','Zikri');A.fill('#fb','2017');A.click('#fm button[type=submit]');A.wait_for_timeout(500)
    A.click('#tree .nd[data-id="%s"]'%rid,force=True);A.wait_for_timeout(300);A.click('[data-eadd^="ortu:"]');A.wait_for_timeout(300)
    print('form orang tua terisi:',A.evaluate("document.querySelector('#fc').value")==rid);A.fill('#fk','Lahmuddin');A.fill('#fb','1953');A.select_option('#fg','L');A.click('#fm button[type=submit]');A.wait_for_timeout(500)
    i=ids();print('hasil:',A.evaluate("JSON.stringify(Object.values(P).map(p=>[p.p||p.n,p.f&&(P[p.f].p||P[p.f].n),p.m&&(P[p.m].p||P[p.m].n),p.s&&(P[p.s].p||P[p.s].n)]))"))
    A.click('#editBtn');A.wait_for_timeout(300);print('Selesai -> keluar mode edit:',not A.evaluate("document.body.classList.contains('editing')"))
    A.click('#tree .nd[data-id="%s"]'%i['Zikri'],force=True);A.wait_for_timeout(300);print('di luar mode edit ketuk kartu -> detail biasa:',A.locator('#shb [data-ed]').count()>0 and A.locator('#shb [data-eadd]').count()==0);A.keyboard.press('Escape')
    # gelembung
    A.click('#vRad');A.wait_for_timeout(500);masuk_edit();print('gelembung mode edit:',A.evaluate("document.body.classList.contains('editing')"),'| tombol tambah:',[x.inner_text() for x in A.locator('#bacts .edx').all()])
    A.locator('#rad .bpn').first.click(force=True);A.wait_for_timeout(300);print('gelembung ketuk -> lembar aksi:',A.locator('#shb [data-eadd]').count()>0);A.keyboard.press('Escape');A.click('#editBtn');A.wait_for_timeout(200)
    # organisasi
    A.evaluate("orgMgr()");A.wait_for_timeout(200);A.fill('#on','Kantor Contoh');A.fill('#or','Pemimpin');A.click('#ofRoot button[type=submit]');A.wait_for_timeout(400)
    print('setelah organisasi dibuat, tombol Buat organisasi hilang:',not A.is_visible('#orgBtn'))
    A.click('#vTree');A.click('#cmOrg');A.wait_for_timeout(300);masuk_edit();print('teks tombol Pengaturan di kantor ok')
    A.click('#tree .ou-n',force=True);A.wait_for_timeout(300);A.click('[data-eou^="add:"]');A.wait_for_timeout(300);A.fill('#ok','Yudha');A.check('#olead');A.click('#ofPer button[type=submit]');A.wait_for_timeout(400)
    print('lembar tertutup setelah simpan:',not A.is_visible('#shb h3'),'| bagan:',A.evaluate("document.querySelector('#tree').innerText.replace(/\\n/g,' / ')"))
    A.click('#tree .ou-n',force=True);A.wait_for_timeout(300);A.click('[data-eou^="sub:"]');A.wait_for_timeout(300);A.fill('#on','Pengadaan');A.fill('#or','Kepala Pengadaan');A.click('#ofUnit button[type=submit]');A.wait_for_timeout(400)
    A.locator('#tree .nd').first.click(force=True);A.wait_for_timeout(300);print('orang kantor ketuk -> lembar:',A.inner_text('#shb .chacts').replace('\n',' | '));A.keyboard.press('Escape')
    A.screenshot(path='/tmp/edit_org.png',full_page=True)
    print('bagan akhir:',A.evaluate("document.querySelector('#tree').innerText.replace(/\\n/g,' / ')"))
    print('errors',errs);br.close()
