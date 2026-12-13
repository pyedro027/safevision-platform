"""Read-only guest QA. Run with the neutral dist, CHROME_PATH and optionally EDGE_PATH."""
import functools, http.server, json, os, threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROUTES = 'inicio projetos studio aurea apresentacao inspecoes relatorios conta configuracoes'.split()
SIZES = [(1920,1080), (1366,768), (1280,720), (768,1024), (375,812)]

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def check(browser, root, target, brand):
    result = dict(version=browser.version, errors=[], failures=[], pages=0, issues=[])
    page = browser.new_page()
    page.on('pageerror',lambda e:result['errors'].append(str(e)[:120]))
    page.on('console',lambda m:result['errors'].append(m.text[:120]) if m.type=='error' else None)
    page.on('response',lambda r:result['failures'].append(r.status) if r.status>=400 else None)
    page.on('requestfailed',lambda r:result['failures'].append([r.failure, r.url.split('/')[-1]]))
    def verify(route):
        expect(page.locator('nav [aria-current=page]')).to_have_attribute('href','#'+route)
        expect(page.locator('h1').first).to_be_visible()
    for w,h in SIZES:
        page.set_viewport_size({'width':w,'height':h})
        for route in ROUTES:
            page.goto("about:blank")
            page.goto(root+'/#'+route)
            verify(route)
            page.reload()
            verify(route)
            page.evaluate('()=>Promise.all([...document.images].map(i=>i.decode()))')
            overflow=page.evaluate("document.documentElement.scrollWidth - innerWidth")
            if overflow>0: result['issues'].append([w,route,overflow])
            if w in (375,1366) and route in ('inicio','aurea','relatorios','studio'):
                page.screenshot(path=target/f'{brand}-{w}-{route}.png')
            result['pages']+=1
        page.evaluate("location.hash='aurea'")
        verify('aurea')
        page.go_back()
        verify('configuracoes')
        page.go_forward()
        verify('aurea')
        page.evaluate("routes=>routes.forEach(r=>location.hash=r)",ROUTES)
        verify('configuracoes')
        print(brand,w,result['pages'],result['issues'],flush=True)
    if brand=='chrome':
        page.set_viewport_size({'width':1280,'height':720})
        page.goto(root+'/#explorar?de=inicio')
        v=page.frame_locator('iframe')
        expect(v.locator('#startButton')).to_be_enabled(timeout=90000)
        # Recovery tears down the frame synchronously. Return the handle before dispatch.
        v.locator('#tour').evaluate("e=>{setTimeout(()=>e.dispatchEvent(new Event('webglcontextlost',{cancelable:true})),50)}")
        expect(page.get_by_text("Modelo indisponível")).to_be_visible(timeout=15000)
        page.get_by_role("button",name="Tentar novamente").click()
        expect(v.locator('#startButton')).to_be_enabled(timeout=90000)
        result['syntheticContextRecovery']=True
    page.close()
    return result

if __name__=='__main__':
    target=Path(os.environ['QA_OUT'])/'matrix'
    target.mkdir(parents=True,exist_ok=True)
    assert json.loads(Path('dist/config.json').read_text())=={}
    with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory='dist')) as server:
        threading.Thread(target=server.serve_forever,daemon=True).start()
        results={}
        with sync_playwright() as pw:
            for brand in ('edge','chrome'):
                exe=os.environ.get(brand.upper()+'_PATH')
                if not exe and brand=='edge': continue
                b=pw.chromium.launch(executable_path=exe,args=['--enable-unsafe-swiftshader'])
                results[brand]=check(b,'http://127.0.0.1:'+str(server.server_port),target,brand)
                (target/'results.json').write_text(json.dumps(results,indent=2),'utf8')
                b.close()
        server.shutdown()
        assert not any(x['issues'] or x['failures'] or x['errors'] for x in results.values()),results
