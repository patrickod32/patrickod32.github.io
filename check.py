from pathlib import Path
from urllib.parse import urlsplit
import re,json,xml.etree.ElementTree as xml
urls={node.text for node in xml.parse('sitemap.xml').findall('.//{*}loc')}
posts=xml.parse('feed.xml').findall('.//item')
assert len(posts)==len(list(Path('reports').glob('*.md')))
for f in Path('.').glob('*.html'):
    s=f.read_text()
    obj=json.loads(re.search(r'application/ld\+json">(.*?)</script>',s)[1])
    assert obj['url'] in urls and f'rel="canonical" href="{obj["url"]}"' in s
    assert s.count('<h1>')==1 and 'name="description"' in s
    assert s.count('https://static.cloudflareinsights.com/beacon.min.js')==1
    assert json.loads(re.search("data-cf-beacon='([^']+)'",s)[1])['token']
    for link in re.findall(r'(?:href|src)="([^"]+)"',s)+[obj['image']]:
        u=urlsplit(link)
        if u.netloc and u.netloc!='patrickodonnell.ie': continue
        p=Path(u.path.lstrip('/') or ('index.html' if u.netloc else f.name))
        assert p.is_file(),(f,link)
        if u.fragment and p.suffix=='.html':
            assert f'id="{u.fragment}"' in p.read_text(),(f,link)
print(len(urls),'pages and',len(posts),'feed entries validated')
