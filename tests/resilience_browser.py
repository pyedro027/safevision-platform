"""Delayed network responses in a disposable browser, never a hosted site."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from stability_browser import Quiet
import functools, http.server, os, sys, threading

root=Path(sys.argv[1])
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=root)) as server, sync_playwright() as pw:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    origin='http://127.0.0.1:'+str(server.server_port)
    browser=pw.chromium.launch(executable_path=os.environ['CHROME_PATH'])
    failures=[]
    def check(fn):
        p=browser.new_page()
        p.set_default_timeout(3800)
        errors=[]
        p.on('pageerror',lambda exc:errors.append(str(exc)))
        p.add_init_script("""const timeout = AbortSignal.timeout.bind(AbortSignal);
            AbortSignal.timeout=ms=>timeout(Math.min(ms,650));""")
        try:
            fn(p)
            assert not errors,errors
            print(fn.__name__,'OK',flush=True)
        except Exception as e:
            print(fn.__name__,'FAIL',str(e)[:185],flush=True)
            failures.append(fn.__name__)
        finally:p.close()
    @check
    def config_timeout(p):
        p.route('**/config.json',lambda r:None)
        p.goto(origin,wait_until='commit')
        expect(p.locator('h1')).to_have_text('Visão geral',timeout=3300)
        expect(p.locator('#feedback')).to_contain_text('conexão')
    @check
    def config_offline(p):
        p.route('**/config.json',lambda r:r.abort('internetdisconnected'))
        p.goto(origin)
        expect(p.locator('#feedback')).to_contain_text('conexão')
        p.goto(origin+'/#aurea')
        expect(p.locator('h1')).to_contain_text('ÁUREA')
    @check
    def cards_timeout(p):
        p.route('**/fichas/R03.json',lambda r:None)
        p.goto(origin+'/#relatorios',wait_until='commit')
        expect(p.get_by_role('alert')).to_contain_text('Falha',timeout=3200)
    @check
    def expired_document_request(p):
        p.route('**/arquivos-base/*',lambda r:None)
        p.goto(origin+'/#studio')
        button=p.locator('[data-studio-action=base]')
        button.click()
        expect(p.locator('.studio-feedback')).to_contain_text('indisponíveis',timeout=3100)
        expect(button).to_be_enabled()
    @check
    def late_error_does_not_override_selection(p):
        held=[]
        p.route('**/arquivos-base/*',lambda r:held.append(r))
        p.goto(origin+'/#studio')
        p.locator('[data-studio-action=base]').click()
        p.wait_for_timeout(120)
        assert held
        p.locator('#studio-files').set_input_files(list((root/'arquivos-base').glob('*.pdf')))
        expect(p.locator('[data-studio-action=import]')).to_be_enabled()
        for req in held:
            try:req.fulfill(status=503)
            except Exception:pass
        p.wait_for_timeout(200)
        expect(p.locator('.studio-feedback')).to_contain_text('oficial identificado',timeout=900)
    @check
    def lightweight_guest(p):
        p.goto(origin+'/#aurea')
        expect(p.locator('h1')).to_be_visible()
        items=p.evaluate("performance.getEntriesByType('resource').map(e=>e.name)")
        assert not any('/vendor/supabase.js' in u or '/assets/recepcao.png' in u for u in items)
    @check
    def studio_cancel(p):
        p.route('**/model-manifest.json',lambda r:None)
        p.goto(origin+'/#studio')
        p.locator('[data-studio-action=demo]').click()
        p.locator('[data-studio-action=cancel]').click()
        p.wait_for_timeout(850)
        expect(p.locator('[data-studio-action=demo]')).to_be_visible()
        expect(p.locator('iframe')).to_have_count(0)
    browser.close()
    server.shutdown()
    assert not failures,failures
