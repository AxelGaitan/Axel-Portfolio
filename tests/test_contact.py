"""Acceptance test for the form using a mocked transport; never send email."""
import os,json,re
from playwright.sync_api import sync_playwright, expect
from test_embedded import embed

def main():
    # Always replace the entire public configuration with a test-only endpoint.
    html,count=re.subn(r'globalThis\.AG_CONTACT\s*=\s*\{[^}]*\};', "globalThis.AG_CONTACT = { endpoint: 'https://formspree.io/f/testfixture', publicEmail: 'contact@example.test' };", embed())
    assert count==1, 'Expected exactly one contact configuration'
    with sync_playwright() as p:
        options={}
        if os.getenv('CHROMIUM_PATH'): options['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**options)
        page=browser.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
        page.route('**/*',lambda route: route.abort())
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        # Inject a transport stub into the test fixture only; no URL navigation or network call.
        fixture=html.replace('initContact();', "globalThis.testRequests=[];globalThis.testReply={status:422,body:{ok:false}};\ninitContact({protocol:'https:',send:async(url,options)=>{\n globalThis.testRequests.push({url,method:options.method,data:Object.fromEntries(options.body.entries())});\n return new Response(JSON.stringify(globalThis.testReply.body),{status:globalThis.testReply.status,headers:{'Content-Type':'application/json'}});\n}});")
        page.set_content(fixture,wait_until='load')
        expect(page.locator('#contact-email')).to_have_attribute('href','mailto:contact@example.test')
        page.locator('#contact-submit').click();assert page.evaluate("testRequests.length") == 0
        page.locator('#contact-name').fill('Test Recruiter')
        page.locator('#contact-email-input').fill('invalid');page.locator('#contact-message').fill('A sample project proposal.')
        page.locator('#contact-submit').click();assert page.evaluate("testRequests.length") == 0
        page.locator('#contact-email-input').fill('recruiter@example.test')
        page.locator('#contact-phone').fill('+1 555 0100');page.locator('#contact-topic').select_option('recruitment')
        page.locator('#contact-submit').click();expect(page.locator('#contact-status')).to_contain_text('could not be confirmed')
        expect(page.locator('#contact-message')).to_have_value('A sample project proposal.')
        requests=page.evaluate('testRequests');assert len(requests)==1
        assert requests[0]['url']=='https://formspree.io/f/testfixture' and requests[0]['method']=='POST'
        assert requests[0]['data']=={'name':'Test Recruiter','email':'recruiter@example.test','phone':'+1 555 0100','topic':'recruitment','message':'A sample project proposal.','_gotcha':''}
        page.evaluate('testReply={status:200,body:{ok:true}}')
        page.locator('#contact-submit').click();expect(page.locator('#contact-status')).to_contain_text('accepted for delivery')
        expect(page.locator('#contact-message')).to_have_value('');expect(page.locator('#contact-phone')).to_have_value('')
        page.locator('[data-language=es]').click();expect(page.locator('#contact-status')).to_contain_text('aceptado para su envío')
        assert page.evaluate('testRequests.length')==2 and not errors,errors
        browser.close()
    print('PASS: browser validation, optional phone, POST payload, mocked failure retains input, mocked success clears input, bilingual feedback, direct mail link; no real submission or email.')
if __name__=='__main__':main()
