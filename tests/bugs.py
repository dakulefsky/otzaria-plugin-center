import pathlib,json
from playwright.sync_api import sync_playwright
cat=[{"id":"a","manifestId":"m","name":"לִמּוּד ש״ס","version":"2.0.0","supportsDirectInstall":True,"downloadUrl":"https://otzaria.org/x"}]
mock="""const C=%s;window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({app:{version:'1.0.0'}}))},call:m=>m==='network.fetchStream'?(async function*(){yield{type:'response',ok:true};yield{type:'data',body:C}})():Promise.resolve(m==='plugin.listInstalled'?{success:true,data:[]}:{success:false})};window.Otzaria.call=(f=>(m,a)=>m==='plugin.requestInstall'?new Promise(r=>setTimeout(()=>r({success:false}),5000)):f(m,a))(window.Otzaria.call)"""%json.dumps(json.dumps(cat))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(mock)
    g.goto(pathlib.Path('index.html').resolve().as_uri());g.wait_for_timeout(700)
    g.fill('#search','לימוד');g.fill('#search','למוד שס');g.wait_for_timeout(300);print('niqqud search',g.locator('.plugin-card').count())
    g.locator('.plugin-card h3').click();d=g.locator('[role=dialog] .action-button')
    print('offline claim',g.locator('text=פועל גם ללא חיבור').count());d.click();print("busy",d.is_disabled(),"focus in dialog",g.evaluate("!!document.activeElement.closest('[role=dialog]')"));g.wait_for_timeout(5600);print('released',d.is_enabled())
    g.keyboard.press('Escape');print('focus back',g.evaluate("document.activeElement.dataset.id"),errs);b.close()
