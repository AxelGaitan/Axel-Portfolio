"""Editorial portfolio acceptance tests against a local HTTP server."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import os
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
EVIDENCE=ROOT/'evidence'; EVIDENCE.mkdir(exist_ok=True)
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass

def main():
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
    Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/'
    try:
        with sync_playwright() as p:
            opts={'headless':True}
            if os.getenv('CHROMIUM_PATH'): opts['executable_path']=os.environ['CHROMIUM_PATH']
            browser=p.chromium.launch(**opts)
            page=browser.new_page(viewport={'width':1440,'height':1000},reduced_motion='reduce')
            errors=[]; external=[]; bad=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('request',lambda r:external.append(r.url) if not r.url.startswith(url) else None)
            page.on('response',lambda r:bad.append(r.url) if r.status>=400 else None)
            page.goto(url); expect(page.locator('h1')).to_have_text('Axel Gaitan.')
            assert page.locator('#preview-image').evaluate('(i)=>i.complete && i.naturalWidth===1440')
            for ident in ('workbook','branchline','topsport','triage','relay'):
                case=page.locator('#'+ident)
                assert case.locator('.links a').count()==4
                for a in case.locator('.links a').all():
                    assert a.get_attribute('href').startswith('https://')
                    assert a.get_attribute('rel')=='noopener noreferrer'
            assert page.locator('#aula-docente a').count()==0
            page.locator('.next').click()
            expect(page.locator('.preview-mat')).to_have_attribute('data-project','branchline')
            expect(page.locator('#preview-demo')).to_have_attribute('href','https://axelgaitan.github.io/business-analytics-dashboard/')
            page.locator('.slide-nav button').last.click()
            expect(page.locator('#preview-demo')).to_be_hidden()
            page.keyboard.press('ArrowRight')
            expect(page.locator('#preview-image')).to_be_visible()
            for i,summary in enumerate(page.locator('summary').all()):
                page.locator('.slide-nav button').nth(i).click()
                expect(summary).to_be_visible()
                expect(page.locator('.index-entry:visible')).to_have_count(1)
                summary.focus();page.keyboard.press('Enter');assert summary.evaluate('(e)=>e.parentElement.open');page.keyboard.press('Enter');assert not summary.evaluate('(e)=>e.parentElement.open')
            page.locator('.prev').click()
            page.locator('summary:visible').click()
            page.locator('.next').click()
            expect(page.locator('#aula-docente details')).to_have_attribute('open','')
            expect(page.locator('details[open]')).to_have_count(1)
            page.evaluate("location.hash='relay'");expect(page.locator('#relay details')).to_have_attribute('open','')
            page.locator('#relay summary').click()
            page.locator('[data-language=es]').click();expect(page.locator('html')).to_have_attribute('lang','es');expect(page.locator('#workbook .demo-link')).to_contain_text('Abrir demo')
            page.reload();expect(page.locator('html')).to_have_attribute('lang','es')
            for lang in ('en','es'):
                page.locator(f'[data-language={lang}]').click()
                for width in (1440,1024,768,530,390,320):
                    page.set_viewport_size({'width':width,'height':900})
                    for opened in (False,True):
                        page.evaluate('(v)=>document.querySelectorAll("details").forEach(d=>d.open=v)',opened)
                        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(lang,width,opened,page.evaluate('document.documentElement.scrollWidth'))
            page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=false)')
            page.locator('[data-language=en]').click();page.set_viewport_size({'width':1440,'height':1000});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'desktop-hero.png'),animations='disabled');page.screenshot(path=str(EVIDENCE/'desktop-full.png'),full_page=True,animations='disabled')
            page.set_viewport_size({'width':390,'height':844});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'mobile-hero.png'),animations='disabled')
            assert not errors,errors;assert not external,external;assert not bad,bad
            browser.close()
        print('PASS: 24 layout states; bilingual persistence, keyboard details, deep links, 20 public evidence links, local image, zero browser errors or external requests.')
    finally:server.shutdown();server.server_close()
if __name__=='__main__':main()
