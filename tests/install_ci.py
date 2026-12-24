"""Install/update flows against a mock that follows Otzaria's bridge (requestInstall returns before the install)."""
import json, pathlib
from playwright.sync_api import sync_playwright, expect

SELF = 'com.dakulefsky.plugin-center'
def plugin(i, uid, **extra):
    return dict(id=i, pluginUid=uid, name=i, version='2.0.0', downloadUrl='/api/plugins/%s/download' % i, downloadCount=1, **extra)
CAT = [plugin('self', SELF), plugin('a', 'u.a'), plugin('b', 'u.b'), plugin('new', 'u.new'), plugin('old', 'u.old', maxAppVersion='0.1.0'), plugin('pre', 'u.pre')]
MOCK = """const realTimeout=setTimeout;window.setTimeout=(f,ms)=>realTimeout(f,Math.min(ms||0,30));
window.M=[['%s','1.0.0'],['u.a','1.0.0'],['u.pre','2.0.0-beta'],['u.b','1.0.0']].map(([pluginId,version])=>({pluginId,version,name:pluginId,enabled:pluginId!=='u.a',sourceType:'packaged'}));
window.calls=[];window.outcome='success';let state='pending';
window.Otzaria={on:(e,f)=>{if(e==='plugin.boot')realTimeout(()=>f({app:{version:'1.0.0'}}))},call:(m,a)=>{
 if(m==='network.fetchStream')return(async function*(){yield{type:'response',ok:true};yield{type:'data',body:a.url.includes('install-token')?'{"token":"t"}':a.url.includes('install-result')?JSON.stringify({status:state}):a.url.includes('downloads.json')?'{"snapshots":{}}':CAT}})();
 if(m==='plugin.listInstalled')return Promise.resolve({success:true,data:M.map(x=>({...x}))});
 if(m==='plugin.requestInstall'){const id=a.url.split('/').at(-2);calls.push(id);state='pending';realTimeout(()=>{if(outcome!=='success'){state='failure';return}const u=id==='self'?'%s':'u.'+id,x=M.find(y=>y.pluginId===u);if(x)x.version='2.0.0';else M.push({pluginId:u,version:'2.0.0',enabled:true});state='success'},150);return Promise.resolve({success:true,data:true})}
 return Promise.resolve({success:false})}};""" % (SELF, SELF)

with sync_playwright() as p:
    browser = p.chromium.launch(); page = browser.new_page(); errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.add_init_script('const CAT=%s;' % json.dumps(json.dumps(CAT)) + MOCK)
    page.goto(pathlib.Path('index.html').resolve().as_uri())
    page.click('[data-mode=all]')
    card = lambda i: page.locator('.plugin-card[data-id="%s"]' % i)
    status = page.locator('#status')
    expect(card('old')).to_contain_text('לא זמין לגרסה זו')
    expect(card('pre').get_by_role('button')).to_have_count(0)
    # cancelled / failed download: no success claim, button returns
    page.evaluate("outcome='failure'")
    card('new').get_by_role('button', name='התקן').click()
    expect(card('a').get_by_role('button')).to_be_disabled()  # one install at a time
    expect(status).to_contain_text('נכשלה או בוטלה')
    expect(card('new').get_by_role('button', name='התקן')).to_be_enabled()
    # fresh install
    page.evaluate("outcome='success'")
    card('new').get_by_role('button', name='התקן').click()
    expect(card('new')).to_contain_text('מותקן')
    # change made in Otzaria's own screen shows up on focus
    page.evaluate("M.find(x=>x.pluginId==='u.b').version='2.0.0';dispatchEvent(new Event('focus'))")
    expect(card('b')).to_contain_text('מותקן')
    page.evaluate("M.find(x=>x.pluginId==='u.b').version='1.0.0';calls.length=0")
    page.click('[data-mode=installed]')
    expect(page.get_by_text('עדכונים זמינים (3)')).to_be_visible()
    page.get_by_role('button', name='עדכון הכל').click()
    expect(status).to_contain_text('עודכנו 3 מתוך 3')
    order = page.evaluate('calls')
    assert sorted(order) == ['a', 'b', 'self'] and order[-1] == 'self', order
    assert not errors, errors
    browser.close()
print('install flows ok')
