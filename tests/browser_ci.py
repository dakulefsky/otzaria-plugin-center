import json
import pathlib
from playwright.sync_api import sync_playwright, expect

catalog = [{"id":str(i),"pluginUid":"plugin."+str(i),"name":f"תוסף {i}","version":"1.0.0","downloadUrl":"/download/"+str(i),"downloadCount":i*400,"publishedAt":"2025-01-01"} for i in range(20)]
mock = """window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({app:{version:'1.0.0'}}),0)},call:(m,a)=>m==='network.fetchStream'?(async function*(){yield {type:'response',ok:true};yield {type:'data',body:a.url.includes('downloads.json')?'{"snapshots":{}}':CAT}})():Promise.resolve(m==='plugin.listInstalled'?{success:true,data:[]}:{success:false})}""".replace("CAT",json.dumps(json.dumps(catalog)))
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width in (360, 800, 1280):
        page=browser.new_page(viewport={"width":width,"height":800})
        errors=[]
        page.on("pageerror",lambda e:errors.append(str(e)))
        page.add_init_script(mock)
        page.goto(pathlib.Path('index.html').resolve().as_uri())
        expect(page.locator('.plugin-card')).to_have_count(6)
        page.click('[data-mode=popular]')
        expect(page.locator('.ranked .plugin-card')).to_have_count(12)
        page.click('[data-mode=all]')
        expect(page.locator('.plugin-card')).to_have_count(20)
        page.get_by_role('button',name='5,000+ הורדות',exact=True).click()
        expect(page.locator('.plugin-card')).to_have_count(7)
        page.fill('#search','19 תוסף')
        expect(page.locator('.plugin-card')).to_have_count(1)
        page.locator('.plugin-card h3').click()
        expect(page.get_by_role('dialog')).to_be_visible()
        page.keyboard.press('Escape')
        expect(page.get_by_role('dialog')).to_have_count(0)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'overflow at {width}'
        assert not errors, errors
        page.close()
    browser.close()
