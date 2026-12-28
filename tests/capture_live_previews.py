"""Capture public demos and the public Aula Docente sign-in screen only.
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
        # Isolated, anonymous session. Never submit or follow sign-in links.
        login = browser.new_page(viewport={'width':1152,'height':648},
                                 device_scale_factor=1.5, reduced_motion='reduce',
                                 locale='es-AR', color_scheme='light')
        try:
            url = 'https://auladocente.app/login'
            response = login.goto(url, wait_until='load', timeout=30000)
            login.get_by_role('heading', name='Iniciar sesión', exact=True).wait_for(timeout=12000)
            login.get_by_role('button', name='Ingresar', exact=True).wait_for(timeout=5000)
            login.wait_for_url(url, timeout=8000)
            login.evaluate('document.fonts.ready')
            fields = login.locator('input:visible')
            if (not response or not response.ok or login.url != url
                    or 'Aula Docente' not in login.locator('body').inner_text()
                    or fields.count() != 2 or login.locator('input[type=password]:visible').count()!=1
                    or any(field.input_value() for field in fields.all())):
                raise RuntimeError('Expected the blank public sign-in form')
            login.screenshot(path=str(OUT/'aula-docente.jpg'), type='jpeg',
                             quality=92, animations='disabled', timeout=15000)
            manifest['aula-docente'] = {
                'src':'assets/captures/aula-docente.jpg',
                'en':'Sign-in screen · Private platform',
                'es':'Inicio de sesión · Plataforma privada',
                'alt':'Aula Docente — Inicio de sesión'
            }
            print('CAPTURED aula-docente')
        except Exception as exc:
            print('UNAVAILABLE aula-docente', type(exc).__name__)
        finally:
            login.close()
        browser.close()
    (OUT.parent/'previews.js').write_text('globalThis.AG_PREVIEWS = '+json.dumps(manifest,ensure_ascii=False)+';\n',encoding='utf-8')
    for html in OUT.parents[1].glob('*.html'):
        import hashlib
        revision = hashlib.sha256((OUT.parent/'previews.js').read_bytes()).hexdigest()[:12]
        html.write_text(html.read_text().replace('src="assets/previews.js"', f'src="assets/previews.js?v={revision}"'))
    print(f'{len(manifest)}/6 live captures available. Unavailable captures retain text fallback.')
if __name__=='__main__': main()
