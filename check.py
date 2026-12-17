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

home=Path('index.html').read_text()
positions=[home.index(f'href="{slug}.html"') for slug in series.SLUGS]
assert positions==sorted(positions,reverse=True)
for number,slug in enumerate(series.SLUGS,1):
    page=Path(slug+'.html').read_text()
    notes=re.findall(r'<p class="series-note">.*?</p>',page)
    assert len(notes)==2 and notes[0]==notes[1]
    assert f'This is Part {number} of a three-part series' in notes[0]
    for i,part in enumerate(series.SLUGS,1):
        assert (f'href="{part}.html"' in notes[0]) == (i!=number)
