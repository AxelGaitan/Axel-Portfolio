"""Create standalone preview and validate the actual embedded application in Chromium."""
import base64,mimetypes,re,os
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT.parent/'Axel_Gaitan_Portfolio_v2_Preview.html'
EVIDENCE=ROOT/'evidence';EVIDENCE.mkdir(exist_ok=True)
def embed():
    html=(ROOT/'index.html').read_text()
    for sheet in ('type0','type1','launch'):
        css=(ROOT/f'assets/{sheet}.css').read_text()
        html=html.replace(f'<link rel="stylesheet" href="assets/{sheet}.css">','<style>'+css+'</style>')
    for name in ['previews.js','launch.js','contact-config.js','contact.js']:
        html=html.replace(f'<script defer src="assets/{name}"></script>','')
    for m in set(re.findall(r'(?:src|href)="(assets/[^"<>]+)"',html)):
        f=ROOT/m
        if f.is_file():
            data='data:'+mimetypes.guess_type(f.name)[0]+';base64,'+base64.b64encode(f.read_bytes()).decode()
            html=html.replace('"'+m+'"','"'+data+'"')
    html=html.replace('</body>','<script>'+(ROOT/'assets/previews.js').read_text()+'\n'+(ROOT/'assets/launch.js').read_text()+'\n'+(ROOT/'assets/contact-config.js').read_text()+'\n'+(ROOT/'assets/contact.js').read_text()+'</script></body>')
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
        expect(page.locator('h1')).to_contain_text('I build with AI')
        for tab in page.locator('[role=tab]').all():
            tab.click()
            expect(page.locator('#'+tab.get_attribute('aria-controls'))).to_be_visible()
        page.locator('[data-language=es]').click()
        expect(page.locator('h1')).to_contain_text('Construyo con IA')
        assert not errors and not external,(errors,external)
        browser.close()
if __name__=='__main__':main()
