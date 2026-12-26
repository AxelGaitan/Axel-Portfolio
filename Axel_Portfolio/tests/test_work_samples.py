"""Ensure the evidence-only edition is independent of direct contact channels."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import os
ROOT=Path(__file__).resolve().parents[1]
def main():
    html=(ROOT/'work-samples.html').read_text()
    for forbidden in ('#contact','contact-form','mailto:','tel:','formspree.io','linkedin.com','upwork.com','contact-config.js','contact.js'):
        assert forbidden not in html, forbidden
    assert html.count('class="demo-link"')==5
    with sync_playwright() as p:
        opts={}
        if os.getenv('CHROMIUM_PATH'):opts['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**opts)
        page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
        errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
        html=html.replace('<link rel="stylesheet" href="assets/site.css">','<style>'+(ROOT/'assets/site.css').read_text()+'</style>')
        for name in ('previews.js','site.js'):
            html=html.replace(f'<script defer src="assets/{name}"></script>','')
        html=html.replace('</body>','<script>'+(ROOT/'assets/previews.js').read_text()+'\n'+(ROOT/'assets/site.js').read_text()+'</script></body>')
        page.set_content(html)
        expect(page.locator('#solutions .service-line')).to_have_count(4)
        expect(page.locator('form')).to_have_count(0)
        expect(page.locator('#work .demo-link')).to_have_count(5)
        for lang in ('en','es'):
            page.locator(f'[data-language={lang}]').click()
            expect(page.locator('html')).to_have_attribute('lang',lang)
            for width in (1440,768,390,320):
                page.set_viewport_size({'width':width,'height':900})
                for expanded in (True,False):
                    page.evaluate('(v)=>document.querySelectorAll("details").forEach(d=>d.open=v)',expanded)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(lang,width,expanded)
        assert not errors,errors
        browser.close()
    print('PASS: evidence-only page, four solution areas, five demo links, 16 layout states, no direct contact channels or JavaScript errors.')
if __name__=='__main__':main()
