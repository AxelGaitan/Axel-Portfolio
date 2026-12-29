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
            page.goto(url); expect(page.locator('h1')).to_contain_text('I build with AI')
            assert page.locator('.hero img').evaluate('(i)=>i.complete && i.naturalWidth>0')
            expect(page.locator('.slide')).to_have_count(6)
            for ident in ('workbook','branchline','topsport','triage','relay'):
                case=page.locator('#'+ident)
                assert case.locator('.links a').count()==4
                for a in case.locator('.links a').all():
                    assert a.get_attribute('href').startswith('https://')
                    assert a.get_attribute('rel')=='noopener noreferrer'
            expect(page.locator('#aula-docente a')).to_have_attribute('href','#contact')
            page.locator('#next').click()
            expect(page.locator('#branchline')).to_be_visible()
            page.locator('#prev').click()
            for tab in page.locator('[role=tab]').all():
                tab.click()
                expect(page.locator('.slide:visible')).to_have_count(1)
                expect(page.locator('#'+tab.get_attribute('aria-controls'))).to_be_visible()
                button=page.locator('.slide:visible .more')
                button.focus()
                for state in ('true','false'):
                    page.keyboard.press('Enter')
                    expect(button).to_have_attribute('aria-expanded',state)
            page.locator('[role=tab]').last.focus()
            page.keyboard.press('ArrowRight')
            expect(page.locator('#workbook')).to_be_visible()
            page.evaluate("location.hash='relay'")
            expect(page.locator('#relay')).to_be_visible()
            page.locator('.neither').click()
            expect(page.locator('#answer')).to_be_visible()
            page.locator('[data-language=es]').click()
            expect(page.locator('h1')).to_contain_text('resuelvo con criterio')
            page.reload()
            expect(page.locator('html')).to_have_attribute('lang','es')
            for lang in ('en','es'):
                page.locator(f'[data-language={lang}]').click()
                for width in (1440,1024,768,530,390,320):
                    page.set_viewport_size({'width':width,'height':900})
                    for tab in page.locator('[role=tab]').all():
                        tab.click()
                        for opened in (True,False):
                            page.locator('.slide:visible .more').click()
                            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(lang,width,opened,tab.inner_text())
                page.set_viewport_size({'width':1280,'height':900})
                assert len(page.locator('.slide .info>.stack').all())==6
                assert page.evaluate("""Array.from(document.querySelectorAll('a[href^="#"]')).every(a=>!!document.getElementById(a.hash.slice(1)))""")
                page.emulate_media(media='print')
                expect(page.locator('.slide:visible')).to_have_count(6)
                expect(page.locator('#contact-form')).to_be_hidden()
                pdf=page.pdf(path=str(EVIDENCE/f'profile-{lang}.pdf'),prefer_css_page_size=True)
                import re
                assert len(re.findall(rb'/Type\s*/Page\b',pdf))==1,lang
                page.emulate_media(media='screen')
            page.evaluate("location.hash=''")
            for tab in page.locator('[role=tab]').all():
                tab.click()
                ident=tab.get_attribute('aria-controls')
                assert page.url.endswith('#'+ident)
                page.reload()
                expect(page.locator('#'+ident)).to_be_visible()
            for link in page.locator('.case-link').all():
                link.click()
                expect(page.locator(link.get_attribute('href'))).to_be_visible()
            page.evaluate("location.hash=''")
            page.locator('[data-language=en]').click();page.set_viewport_size({'width':1440,'height':1000});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'desktop-hero.png'),animations='disabled');page.screenshot(path=str(EVIDENCE/'desktop-full.png'),full_page=True,animations='disabled')
            page.set_viewport_size({'width':390,'height':844});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'mobile-hero.png'),animations='disabled')
            assert not errors,errors;assert not external,external;assert not bad,bad
            browser.close()
        print('PASS: 144 layout states; bilingual persistence, keyboard details, deep links, 20 public evidence links, local image, zero browser errors or external requests.')
    finally:server.shutdown();server.server_close()
if __name__=='__main__':main()
