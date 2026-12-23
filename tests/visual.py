import pathlib,json,datetime
from playwright.sync_api import sync_playwright
t=datetime.date.today();cat=[{"id":str(i),"manifestId":f"m{i}","name":f"תוסף {i}","version":"2.0.0","supportsDirectInstall":True,"downloadUrl":"https://otzaria.org/x","shortDescription":"תיאור קצר של התוסף","author":"מחבר","downloadCount":i*400+100} for i in range(12)]
trend={"snapshots":{str(t-datetime.timedelta(7)):{str(i):i*300 for i in range(12)},str(t):{str(i):i*400+100 for i in range(12)}}}
mine=[{"pluginId":"m1","name":"a","version":"1.0.0","enabled":True},{"pluginId":"m2","name":"b","version":"2.0.0","enabled":True},{"pluginId":"zz","name":"תוסף אחר","version":"1.0"}]
mock="""const C=%s,T=%s,M=%s;window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')setTimeout(()=>f({app:{version:'1.0.0'},theme:window.TH}))},call:(m,a)=>m==='network.fetchStream'?(async function*(){yield{type:'response',ok:true};yield{type:'data',body:a.url.includes('githubusercontent')?T:C}})():Promise.resolve(m==='plugin.listInstalled'?{success:true,data:M}:{success:false})}"""%(json.dumps(json.dumps(cat)),json.dumps(json.dumps(trend)),json.dumps(mine))
dark="window.TH={mode:'dark',colorScheme:{surface:'#171915',onSurface:'#e6e6df',onSurfaceVariant:'#b4b8ac',outlineVariant:'#3a3e35',primary:'#a9c49a',secondaryContainer:'#333c2e',surfaceContainerLow:'#20231d',surfaceContainerHigh:'#2b2f27'}};"
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,th,tab in [('wide',1200,'','home'),('dark',420,dark,'installed')]:
        g=b.new_page(viewport={"width":w,"height":900});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.add_init_script(th+mock)
        g.goto(pathlib.Path('index.html').resolve().as_uri());g.wait_for_timeout(700);g.click(f'[data-mode={tab}]');g.wait_for_timeout(200);g.wait_for_timeout(6200);g.screenshot(path=f'/tmp/{name}.png',full_page=True);print(name,g.locator('h2').all_inner_texts(),errs)
    b.close()
