import pathlib,json
from playwright.sync_api import sync_playwright
cat=[None,{},{"id":1,"name":"מספר"},{"id":"x","name":"x","tags":"str","versions":[None],"supportsDirectInstall":True,"downloadCount":"12","originalDate":"bad","author":None},{"id":"y","name":"<img src=q onerror=alert(1)>","screenshots":[5],"tags":[None,3],"ratingAvg":"z"},{"id":"y","name":"dup"}]
mock="""const C=%s;window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({}))},call:m=>m==='network.fetchStream'?(async function*(){yield{type:'response',ok:true};yield{type:'data',body:C}})():Promise.resolve(m==='plugin.listInstalled'?{success:true,data:[null,{pluginId:'q'}]}:{success:false})}"""%json.dumps(json.dumps(cat))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(mock)
    g.goto(pathlib.Path('index.html').resolve().as_uri());g.wait_for_timeout(700)
    for t in ['all','popular','installed','home']: g.click(f'[data-mode={t}]');print(t,g.locator('.plugin-card').count())
    for i in range(g.locator('.plugin-card h3').count()): g.locator('.plugin-card h3').nth(i).click();g.keyboard.press('Escape')
    print(errs);b.close()
