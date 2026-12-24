"""Run snapshot.py on fake days (no network), then rank its output with the app's trending()."""
import pathlib,shutil,tempfile,json,subprocess,datetime,io,urllib.request,os,runpy
root=pathlib.Path(__file__).resolve().parent.parent; tmp=pathlib.Path(tempfile.mkdtemp()); (tmp/'data').mkdir(); (tmp/'data/downloads.json').write_text('{"snapshots":{}}')
real=datetime.datetime; os.chdir(tmp)
for day in range(0,60):
    if day%7==5: continue  # missed run
    class D(real):
        @classmethod
        def now(c,tz=None): return real(2026,1,1,9,tzinfo=tz)+datetime.timedelta(day)
    datetime.datetime=D
    cat=[{"id":"big","downloadCount":9000+day*20},{"id":"rising","downloadCount":100+day*25},{"id":"flat","downloadCount":500}]
    urllib.request.urlopen=lambda *a,**k:io.BytesIO(json.dumps(cat).encode())
    runpy.run_path(str(root/'tools/snapshot.py'),run_name='__main__')
data=json.loads((tmp/'data/downloads.json').read_text())
js="const {trending}=require(%s),d=%s,items=['big','rising','flat'].map(id=>({id})),t=Math.floor(Date.parse(Object.keys(d.snapshots).sort().pop())/86400000);console.log(JSON.stringify([7,30].map(w=>trending(items,d,t,w).map(p=>p.id))))"%(json.dumps(str(root/'app.js')),json.dumps(data))
print('days kept',len(data['snapshots']),'firstSeen',len(data['firstSeen']),subprocess.check_output(['node','-e',js],text=True).strip())
