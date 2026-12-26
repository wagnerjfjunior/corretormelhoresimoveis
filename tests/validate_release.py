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
assert any(x.get('@type')=='WebSite' and x.get('url')==url for x in page.schema)
assert 'corretoresmelhoresimoveis.com.br' not in html
assert {'https://www.moretegra.com.br/','https://jordanacyrela.com.br/','https://www.morejardimdasperdizes.com.br/'} <= set(page.links)
for name in ['bootstrap/BOOTSTRAP_CANONICO.md','handoffs/CURRENT.md','docs/PROJECT_STATUS.md','docs/NEXT_SAFE_ACTION.md','docs/BLOCKED_ACTIONS.md','docs/governance/sfjm-continuity-policy.md','config/project.yaml','config/specialists.yaml','config/sfjm.yaml']:
    assert Path(name).read_text().strip(), name
config=json.loads(Path('vercel.json').read_text())
assert config['git']['deploymentEnabled']=={'main':True,'*':False}
print('Homepage and governance static checks passed')
