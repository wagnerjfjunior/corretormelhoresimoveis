from pathlib import Path
from html.parser import HTMLParser
import json

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.h1=0; self.ids=[]; self.links=[]; self.canonical=[]; self.og=[]; self.lang=None; self.schema=[]; self.in_schema=False
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='html': self.lang=a.get('lang')
        if tag=='h1': self.h1+=1
        if 'id' in a: self.ids.append(a['id'])
        if tag=='a': self.links.append(a.get('href',''))
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a.get('href'))
        if tag=='meta' and a.get('property')=='og:url': self.og.append(a.get('content'))
        if tag=='script' and a.get('type')=='application/ld+json': self.in_schema=True
    def handle_endtag(self, tag):
        if tag=='script': self.in_schema=False
    def handle_data(self, data):
        if self.in_schema: self.schema.append(json.loads(data))

page=Page(); html=Path('index.html').read_text(); page.feed(html)
url='https://www.corretormelhoresimoveis.com.br/'
assert page.lang=='pt-BR' and page.h1==1
assert page.canonical==[url] and page.og==[url]
assert len(page.ids)==len(set(page.ids))
assert all(x[1:] in page.ids for x in page.links if x.startswith('#'))
nodes=[n for x in page.schema for n in x.get('@graph',[x])]
assert any(x.get('@type')=='WebSite' and x.get('url')==url for x in nodes)
assert any(x.get('@type')=='WebPage' and x.get('url')==url for x in nodes)
assert len({x['@id'] for x in nodes})==len(nodes)
assert 'corretoresmelhoresimoveis.com.br' not in html
assert {'https://www.moretegra.com.br/','https://jordanacyrela.com.br/'} <= set(page.links)
for name in ['bootstrap/BOOTSTRAP_CANONICO.md','handoffs/CURRENT.md','docs/PROJECT_STATUS.md','docs/NEXT_SAFE_ACTION.md','docs/BLOCKED_ACTIONS.md','docs/governance/sfjm-continuity-policy.md','config/project.yaml','config/specialists.yaml','config/sfjm.yaml']:
    assert Path(name).read_text().strip(), name
config=json.loads(Path('vercel.json').read_text())
assert config['git']['deploymentEnabled']=={'main':True,'*':False}
assert 'https://www.googletagmanager.com' not in html and 'googletagmanager.com/ns.html' not in html
assert html.count('src="/assets/consent.js"')==1
assert html.count('data-incorporadora=')==2
assert 'id="privacidade"' in html
assert Path('favicon.svg').exists()
assert 'Sitemap: '+url+'sitemap.xml' in Path('robots.txt').read_text()
import xml.etree.ElementTree as ET
root=ET.parse('sitemap.xml').getroot()
assert [n.text for n in root.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]==[url]
m=json.loads(Path('config/measurement.json').read_text())
assert m['gtm_id']=='GTM-NG96WGN9' and m['measurement_id']=='G-8754X9G926'
js=Path('assets/consent.js').read_text()
assert m['gtm_id'] in js and 'ENABLE_GTM=false' in js
assert 'ad_storage:"denied"' in js and 'ad_user_data:"denied"' in js and 'ad_personalization:"denied"' in js
assert 'Aceitar todos' in js and 'Recusar todos' in js and 'Personalizar preferências' in js
assert 'version:3' in js and 'DAYS=365' in js and 'CLARITY=null' in js
assert 'GTM-PGCR4R47' not in js and 'yyop6wf72m' not in js
assert 'if(!ENABLE_GTM||!live||gtmStarted)return' in js
adoption=json.loads(Path('docs/frameworks/resf/ADOPTION.yaml').read_text())
assert adoption['framework']['provider_ref']=='a7a7d1cd6f475f052641a211c70f6ec9a30b2fdf'
assert adoption['adoption']['mode']=='SELECTIVE'
assert {'RESF-SEO','RESF-GEO-AEO','RESF-TRACKING','RESF-CONSENT'} <= set(adoption['adoption']['modules'])
print('Homepage, SEO, consent safeguards and governance static checks passed')
