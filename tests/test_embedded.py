"""Create standalone preview and validate the actual embedded application in Chromium."""
import base64,mimetypes,re,os
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'Axel_Gaitan_Editorial_v0.6_Preview.html'
EVIDENCE=ROOT/'evidence';EVIDENCE.mkdir(exist_ok=True)
def embed():
    html=(ROOT/'index.html').read_text()
    css=(ROOT/'assets/site.css').read_text()
    html=html.replace('<link rel="stylesheet" href="assets/site.css">','<style>'+css+'</style>')
    for name in ['previews.js','site.js','contact-config.js','contact.js']:
        html=html.replace(f'<script defer src="assets/{name}"></script>','')
    for m in set(re.findall(r'(?:src|href)="(assets/[^"<>]+)"',html)):
        f=ROOT/m
        if f.is_file():
            data='data:'+mimetypes.guess_type(f.name)[0]+';base64,'+base64.b64encode(f.read_bytes()).decode()
            html=html.replace('"'+m+'"','"'+data+'"')
    html=html.replace('</body>','<script>'+(ROOT/'assets/previews.js').read_text()+'\n'+(ROOT/'assets/site.js').read_text()+'\n'+(ROOT/'assets/contact-config.js').read_text()+'\n'+(ROOT/'assets/contact.js').read_text()+'</script></body>')
    OUT.write_text(html,encoding='utf-8')
    return html

def main():
    html=embed()
    with sync_playwright() as p:
        opts={}
        if os.getenv('CHROMIUM_PATH'): opts['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**opts)
        page=browser.new_page(viewport={'width':1440,'height':1000},reduced_motion='reduce')
        errors=[];external=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:external.append(r.url) if r.url.startswith('http') else None)
        page.set_content(html,wait_until='load')
        expect(page.locator('h1')).to_have_text('Axel Gaitan.')
        assert page.locator('#portrait-image').evaluate('(i)=>i.complete && i.naturalWidth===512 && i.naturalHeight===640')
        expect(page.locator('.portrait-placeholder')).to_be_hidden()
        assert page.locator('#preview-image').evaluate('(i)=>i.complete && i.naturalWidth===1440')
        for ident in ('workbook','branchline','topsport','triage','relay'):
            case=page.locator('#'+ident)
            assert case.locator('.links a').count()==4
            page.locator('.slide-nav button').nth(('workbook','branchline','topsport','triage','relay').index(ident)).click()
            expect(page.locator('.preview-mat')).to_have_attribute('data-project',ident)
            expect(page.locator('#preview-demo')).to_have_attribute('href',case.locator('.demo-link').get_attribute('href'))
            if ident!='workbook': expect(page.locator('#preview-placeholder')).to_be_visible()
        page.locator('.next').click()
        expect(page.locator('#preview-demo')).to_be_hidden()
        expect(page.locator('#preview-placeholder')).to_contain_text('Private product')
        assert page.locator('#aula-docente a').count()==0
        for i,summary in enumerate(page.locator('summary').all()):
            page.locator('.slide-nav button').nth(i).click()
            summary.focus();page.keyboard.press('Enter');assert summary.evaluate('(e)=>e.parentElement.open');page.keyboard.press('Enter');assert not summary.evaluate('(e)=>e.parentElement.open')
        for lang in ('en','es'):
            page.locator(f'[data-language={lang}]').click()
            expect(page.locator('html')).to_have_attribute('lang',lang)
            for width in (1440,1024,768,600,530,390,320):
                page.set_viewport_size({'width':width,'height':900})
                for opened in (False,True):
                    page.evaluate('(v)=>document.querySelectorAll("details").forEach(d=>d.open=v)',opened)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(lang,width,opened,page.evaluate('document.documentElement.scrollWidth'))
        page.evaluate('document.querySelectorAll("details").forEach(d=>d.open=false)')
        page.locator('[data-language=en]').click();page.set_viewport_size({'width':1440,'height':1000})
        page.locator('.slide-nav button').first.click();page.locator('#workbook summary').blur();page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'desktop-hero.png'),animations='disabled');page.screenshot(path=str(EVIDENCE/'desktop-full.png'),full_page=True,animations='disabled')
        page.locator('.slide-nav button').nth(1).click();page.locator('#work').scroll_into_view_if_needed();page.screenshot(path=str(EVIDENCE/'desktop-index.png'),animations='disabled')
        page.set_viewport_size({'width':390,'height':844});page.evaluate('scrollTo(0,0)');page.screenshot(path=str(EVIDENCE/'mobile-hero.png'),animations='disabled')
        page.locator('#contact').scroll_into_view_if_needed()
        page.locator('#contact-name').fill('Demo Recruiter');page.locator('#contact-email-input').fill('recruiter@example.test');page.locator('#contact-message').fill('This is a sample recruitment inquiry.')
        page.locator('#contact-submit').click();expect(page.locator('#contact-status')).to_contain_text('no message was sent')
        expect(page.locator('#contact-message')).to_have_value('This is a sample recruitment inquiry.')
        page.locator('[data-language=es]').click();expect(page.locator('#contact-status')).to_contain_text('no se envió')
        page.locator('#contact-form').evaluate('(f)=>f.reset()');page.reload();page.set_content(html,wait_until='load')
        page.locator('[data-language=es]').click();page.set_viewport_size({'width':1440,'height':1000});page.locator('#contact').scroll_into_view_if_needed();page.locator('#contact').screenshot(path=str(EVIDENCE/'desktop-contact.png'),animations='disabled')
        page.set_viewport_size({'width':390,'height':844});page.locator('#contact').screenshot(path=str(EVIDENCE/'mobile-contact.png'),animations='disabled')
        assert not errors,errors;assert not external,external
        browser.close()
    print('PASS: 28 layout states, 6 case preview states, language toggle, keyboard disclosure, real prototype image, public links and no JavaScript errors or external requests.')
if __name__=='__main__':main()
