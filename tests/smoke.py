import pathlib,json
from playwright.sync_api import sync_playwright
cat=[{"id":str(i),"name":f"תוסף {i}","downloadCount":i*400,"originalDate":"2025-01-01"} for i in range(20)]
mock="window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({app:{version:'1.0.0'}}))},call:(m)=>m==='network.fetchStream'?(async function*(){yield{type:'response',ok:true};yield{type:'data',body:%s}})():Promise.resolve({success:false})}"%json.dumps(json.dumps(cat))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={"width":380,"height":800});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(mock)
    g.goto(pathlib.Path('index.html').resolve().as_uri());g.wait_for_timeout(800)
    n=lambda:g.locator('.plugin-card').count()
    print('home',n());g.click('[data-mode=all]');print('all',n());g.click('text=5,000+ הורדות');print('5000+',n());g.fill('#search','תוסף 1');g.wait_for_timeout(300);print('5000+ search',n())
    g.locator('.plugin-card').first.click();print('dialog',g.locator('[role=dialog]').count());g.keyboard.press('Escape');print('closed',g.locator('[role=dialog]').count()==0)
    print('overflow',g.evaluate('document.documentElement.scrollWidth>innerWidth'),'errors',errs);b.close()
