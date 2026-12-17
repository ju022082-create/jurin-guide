from playwright.sync_api import sync_playwright
import os
from pathlib import Path
Path("/tmp/jurin-qa").mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('JURIN_CHROMIUM') or None,headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--single-process','--no-zygote'])
 page=b.new_page(viewport={'width':1440,'height':1050}, device_scale_factor=1)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto('http://localhost:8765/',wait_until='networkidle');page.wait_for_function("document.querySelector('#data-table table') !== null")
 assert page.locator('#load-error').is_hidden();assert page.evaluate('window.scrollY')==0;page.screenshot(path='/tmp/jurin-qa/learn.png',full_page=True)
 page.get_by_role('button',name='패턴 분석',exact=True).click();page.wait_for_timeout(300)
 assert '705건' in page.locator('#stats').inner_text() and '49.6%' in page.locator('#stats').inner_text();page.screenshot(path='/tmp/jurin-qa/analysis.png',full_page=True)
 page.select_option('#stock','005930');page.select_option('#horizon','5');page.click('#run');assert '삼성전자' in page.locator('#result-context').inner_text();page.select_option('#case-filter','down');assert page.locator('#case-caption .down').count()==1
 page.click('#case-next');page.select_option('#rule','double');page.select_option('#volume','3');page.click('#run');assert page.locator('#stats').is_visible()
 page.get_by_role('button',name='실전 연습',exact=True).click();page.get_by_role('button',name='상승',exact=True).click();assert page.locator('#quiz-result').is_visible() and '/ 1' in page.locator('#score').inner_text();page.screenshot(path='/tmp/jurin-qa/practice.png',full_page=True);page.click('#quiz-new');assert page.locator('#quiz-result').is_hidden()
 page.get_by_role('button',name='데이터',exact=True).click();assert page.locator('#data-table tbody tr').count()==4;page.screenshot(path='/tmp/jurin-qa/data.png',full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.get_by_role('button',name='차트 입문',exact=True).click();page.wait_for_timeout(150);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path='/tmp/jurin-qa/mobile.png',full_page=True);page.get_by_role('button',name='패턴 분석',exact=True).click();page.wait_for_timeout(150);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');page.screenshot(path='/tmp/jurin-qa/mobile-analysis.png',full_page=True)
 assert not errors,errors
 print('PASS: desktop/mobile nav, data loaded; default independent verified count/rate, stock/rule/horizon/volume filters, case browsing, quiz reveal/reset; no page errors or mobile horizontal overflow.');b.close()
