"""Capture public portfolio demos into the built site, never private projects.
Run on a network-enabled machine after npm run build. Failures leave the existing
honest text fallback; a manifest reports exactly which screenshots were captured.
"""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'dist'/'assets'/'captures'
BASE='https://axelgaitan.github.io/'
# Guard against unrelated pages and common hosting error pages.
CASES={
 'workbook':('python-business-automation/',r'Workbook Studio'),
 'branchline':('business-analytics-dashboard/',r'Branchline'),
 'topsport':('TopSport_Ecommerce_web/',r'TopSport'),
 'triage':('business-analytics-dashboard/triage/',r'Triage Desk'),
 'relay':('business-analytics-dashboard/relay/',r'Relay'),
}
def main():
    import re
    OUT.mkdir(parents=True,exist_ok=True)
    manifest={}
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for ident,(path,pattern) in CASES.items():
            page=browser.new_page(viewport={'width':1440,'height':950},device_scale_factor=1,reduced_motion='reduce')
            url=BASE+path
            try:
                response=page.goto(url,wait_until='load',timeout=45000)
                if not response or not response.ok or page.url!=url:
                    raise RuntimeError('Unexpected response or URL')
                if not re.search(pattern,page.title()+' '+page.locator('body').inner_text()[:3000],re.I):
                    raise RuntimeError('Project identifier not found')
                page.evaluate('document.fonts.ready')
                page.locator('body').wait_for(state='visible')
                if page.locator('img').count():
                    page.evaluate('Promise.all([...document.images].filter(i=>i.loading!=="lazy").map(i=>i.decode().catch(()=>{})))')
                page.screenshot(path=str(OUT/(ident+'.jpg')),type='jpeg',quality=86,animations='disabled',timeout=15000)
                manifest[ident]={'src':'assets/captures/'+ident+'.jpg','en':'Public browser demo · screenshot','es':'Demo web pública · captura','alt':ident+' public browser demo'}
                print('CAPTURED',ident)
            except Exception as exc:
                print('UNAVAILABLE',ident,str(exc)[:200])
            finally:
                page.close()
        browser.close()
    (OUT.parent/'previews.js').write_text('globalThis.AG_PREVIEWS = '+json.dumps(manifest,ensure_ascii=False)+';\n',encoding='utf-8')
    print(f'{len(manifest)}/5 live captures available. Unavailable captures retain text fallback.')
if __name__=='__main__': main()
