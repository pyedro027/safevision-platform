"""Measure only local, disposable builds. No account configuration or credentials."""
import argparse, functools, http.server, json, os, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def audit(browser,origin,seconds,out):
    result=dict(browser=browser.version, errors=[], failed=[], metrics=[], rounds=[])
    page=browser.new_page(viewport={"width":1280,"height":720})
    page.on('pageerror',lambda e:result['errors'].append(str(e)[:160]))
    page.on("console",lambda m:result['errors'].append(m.text[:160]) if m.type=="error" else None)
    page.on('response',lambda r:result['failed'].append([r.status,r.url.split('/')[-1]]) if r.status>=400 else None)
    page.on('requestfailed',lambda r:result['failed'].append([r.failure,r.url.split('/')[-1]]))
    page.add_init_script("""window.longTasks=[];new PerformanceObserver(l=>window.longTasks.push(...l.getEntries().map(e=>Math.round(e.duration)))).observe({type:'longtask',buffered:true});""")
    cdp=page.context.new_cdp_session(page)
    cdp.send("Performance.enable")
    def metric():
        return {e["name"]:e["value"] for e in cdp.send("Performance.getMetrics")["metrics"] if e["name"] in ('JSHeapUsedSize','JSHeapTotalSize','TaskDuration','Nodes','JSEventListeners','Documents','Frames')}
    def save():
        out.write_text(json.dumps(result,ensure_ascii=False,indent=1),'utf8')
    def go(route):
        page.evaluate("h=>location.hash=h",route)
    def snapshot():
        return page.evaluate("""()=>({resources:performance.getEntriesByType("resource").length,
         bytes:performance.getEntriesByType("resource").reduce((s,e)=>s+e.transferSize,0),
         ready:Math.round(performance.now()),longTasks:window.longTasks.slice()})""")
    for route in ['inicio','aurea','conta']:
        cdp.send('Network.clearBrowserCache')
        page.goto('about:blank')
        page.goto(origin+'/#'+route)
        expect(page.locator('h1').first).to_be_visible()
        page.evaluate('()=>Promise.all([...document.images].map(i=>i.decode()))')
        result["metrics"].append(dict(route=route,**snapshot()))
    save()
    start=time.monotonic()
    while True:
        t=time.monotonic()
        go("explorar?de=inicio")
        v=page.frame_locator('iframe')
        expect(v.locator('#startButton')).to_be_enabled(timeout=150000)
        v.locator('#screenMode').check()
        v.locator('#startButton').click()
        expect(v.locator('#roomName')).to_contain_text("Recep",timeout=30000)
        elapsed=time.monotonic()-t
        f=page.frames[-1]
        info=f.evaluate("""async()=>{const a=window.__tourDebug, s=a.snapshot(),tm=[],draws=[];
            const observer=a.scene.onAfterRenderObservable.add(()=>{tm.push(performance.now());draws.push(a.engine._drawCalls.current)});
            await new Promise(done=>setTimeout(done,4000));a.scene.onAfterRenderObservable.remove(observer);
            const gaps=tm.slice(1).map((v,i)=>v-tm[i]).sort((a,b)=>a-b);
            return {profile:s.quality,drawCalls:Math.round((draws.at(-1)-draws[0])/(draws.length-1)),engine:s.babylon,active:a.scene.getActiveMeshes().length,
            vertices:s.totalVertices,materials:s.materials,textures:s.textures,load:s.loadMs,frames:tm.length,
            fps:(tm.length-1)*1000/(tm.at(-1)-tm[0]),median_ms:gaps[Math.floor(gaps.length*.5)],p95_ms:gaps[Math.floor(gaps.length*.95)],
            tasks:window.longTasks.slice(),resources:performance.getEntriesByType('resource').length,bytes:performance.getEntriesByType('resource').reduce((s,e)=>s+e.transferSize,0)} }""")
        assert info['frames'] and info['active'] and info['drawCalls'],info
        if seconds:
            for code in ['A08','A04','C01','A01']:
                v.locator('#roomsButton').click()
                v.locator('[data-room='+code+']').click()
            f.evaluate("""()=>{const a=__tourDebug;a.nav.teleport([1.6,7.8,1.55],[1.6,10,1.4]);a.ui.useDoor()}""")
            f.wait_for_function("__tourDebug.model.doors.find(d=>d.id.includes('P11')).fraction===1",timeout=15000)
            v.locator('#risksButton').click()
            for i in range(1,6):
                v.locator('[data-risk=R0%d]'%i).click()
                for state in ('CORR','PROB'):v.locator('[data-state='+state+']').click()
        page.locator('[data-tool=back]').click()
        expect(page.locator('iframe')).to_have_count(0)
        for route in ('studio','inspecoes','relatorios','projetos','apresentacao','aurea'):
            go(route)
            expect(page.locator('nav [aria-current=page]')).to_have_attribute('href','#'+route)
        if seconds:page.wait_for_timeout(7500)
        raw=metric()
        cdp.send("HeapProfiler.collectGarbage")
        row=dict(seconds=round(time.monotonic()-start,2),ready_s=round(elapsed,3),scene=info,raw=raw,gc=metric())
        result['rounds'].append(row)
        print(len(result['rounds']),row['seconds'],elapsed,info['fps'],row['gc'],flush=True)
        save()
        if row['seconds']>=seconds:break
    page.close()
    assert not result["errors"] and not result['failed'],result['errors']+result['failed']

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('dist',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--seconds',type=int,default=0)
    args=parser.parse_args()
    assert json.loads((args.dist/'config.json').read_text())=={}
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=args.dist)) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        with sync_playwright() as pw:
            b=pw.chromium.launch(executable_path=os.environ['CHROME_PATH'],args=['--enable-unsafe-swiftshader'])
            audit(b,'http://127.0.0.1:'+str(server.server_port),args.seconds,args.out)
            b.close()
        server.shutdown()
