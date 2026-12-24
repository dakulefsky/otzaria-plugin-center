import pathlib,json
from playwright.sync_api import sync_playwright
cat=[{"id":i,"manifestId":i,"name":i,"version":"2.0.0","supportsDirectInstall":True,"downloadUrl":"https://otzaria.org/"+i} for i in "ab"]
mock="""const C=%s,M=[{pluginId:'a',version:'1.0.0'},{pluginId:'b',version:'1.0.0'}];let n=0;window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({app:{version:'1.0.0'}}))},call:m=>m==='network.fetchStream'?(async function*(){yield{type:'response',ok:true};yield{type:'data',body:C}})():Promise.resolve(m==='plugin.listInstalled'?{success:true,data:M.map(x=>({...x}))}:{success:false})};const base=window.Otzaria.call;window.Otzaria.call=(m,a)=>{if(m==='plugin.requestInstall'){const x=M.find(y=>a.url.endsWith('/'+y.pluginId));setTimeout(()=>x.version='2.0.0',500);return Promise.resolve({success:true,data:true})}return base(m,a)}"""%json.dumps(json.dumps(cat))
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(mock)
    g.goto(pathlib.Path('index.html').resolve().as_uri());g.wait_for_timeout(700);g.click('[data-mode=installed]');g.click('text=עדכון הכל');g.wait_for_timeout(16000)
    print(g.locator('#status').inner_text(),errs);b.close()
