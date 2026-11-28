"""Browser automation against a local, synthetic BI page. No external credentials."""
import os
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
from .store import connect, publish, generate_alerts, SEED

def collect(url='http://127.0.0.1:8765/mock-bi', scenario=0):
    u=urlparse(url)
    if u.scheme!='http' or u.hostname!='127.0.0.1' or u.path!='/mock-bi' or u.query or u.fragment or u.username or u.password: raise ValueError('Somente fonte de demonstração local permitida.')
    if scenario not in (0,1,2): raise ValueError('Cenário inválido.')
    with sync_playwright() as p:
        opts={'headless':True}
        if os.getenv('CHROMIUM_PATH'): opts['executable_path']=os.environ['CHROMIUM_PATH']
        browser=p.chromium.launch(**opts)
        try:
            page=browser.new_page()
            page.goto(f'{url}?scenario={scenario}',wait_until='domcontentloaded',timeout=15000)
            return extract(page)
        finally: browser.close()

def extract(page):
    """Extract records from a loaded page (also usable with an offline test fixture)."""
    page.locator('#apply').click()
    page.locator('#ready').wait_for(state='visible',timeout=10000)
    rows=[]
    for tr in page.locator('#records tbody tr').all():
        fields=tr.locator('td').all_text_contents()
        if len(fields)!=5: raise ValueError('Estrutura inesperada na fonte.')
        rows.append(dict(zip(('id','title','team','state','due'),[x.strip() for x in fields])))
    if len(rows)!=len(SEED): raise ValueError('Coleta incompleta: publicação cancelada.')
    return rows

def run(url, scenario=0, db=None):
    rows=collect(url,scenario)
    c=connect(db) if db else connect()
    try:
        result=publish(c,rows); result['alerts_created']=generate_alerts(c); return result
    finally: c.close()
