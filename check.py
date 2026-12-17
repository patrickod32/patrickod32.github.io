from pathlib import Path
from urllib.parse import urlsplit
import series
import re,json,xml.etree.ElementTree as xml
urls={node.text for node in xml.parse('sitemap.xml').findall('.//{*}loc')}
posts=xml.parse('feed.xml').findall('.//item')
assert len(posts)==len(list(Path('reports').glob('*.md')))+len(series.SLUGS)-1
for f in Path('.').glob('*.html'):
    s=f.read_text()
    obj=json.loads(re.search(r'application/ld\+json">(.*?)</script>',s)[1])
    assert obj['url'] in urls and f'rel="canonical" href="{obj["url"]}"' in s
    assert s.count('<h1>')==1 and 'name="description"' in s
    assert s.count('https://static.cloudflareinsights.com/beacon.min.js')==1
    assert Path('analytics/load.js').read_text() in s
    for link in re.findall(r'(?:href|src)="([^"]+)"',s)+[obj['image']]:
        u=urlsplit(link)
        if u.netloc and u.netloc!='patrickodonnell.ie': continue
        p=Path(u.path.lstrip('/') or ('index.html' if u.netloc else f.name))
        if p.is_dir(): p=p/'index.html'
        assert p.is_file(),(f,link)
        if u.fragment and p.suffix=='.html':
            assert f'id="{u.fragment}"' in p.read_text(),(f,link)
print(len(urls),'pages and',len(posts),'feed entries validated')

assert 'beacon.min.js' not in Path('analytics/index.html').read_text()
assert {p['url'] for p in json.loads(Path('monitor.json').read_text())['pages']}==urls

for slug in series.SLUGS:
    page=Path(slug+'.html').read_text()
    menus=re.findall(r'<nav class="parts".*?</nav>',page)
    assert len(menus)==2 and menus[0]==menus[1]
    assert menus[0].count('aria-current="page"')==1
    for i,part in enumerate(series.SLUGS,1):
        assert f'href="{part}.html"' in menus[0] and f'>Part {i}</a>' in menus[0]
