from pathlib import Path
from datetime import date
from html import escape as e
import subprocess,re,json
import xml.etree.ElementTree as ET
from cards import card
import series
from content import summaries, projects

root=Path(__file__).resolve().parent
base='https://patrickodonnell.ie/'
author='Patrick O’Donnell'
bio='Independent AI safety research by Patrick O’Donnell on mechanistic interpretability, AI control and alignment. Read articles, experiments and code.'
person={'@type':'Person','@id':base+'#patrick','name':author,'url':base,'sameAs':['https://github.com/patrickod32','https://www.lesswrong.com/users/patrick0d','https://x.com/patrick0d'],'knowsAbout':['Mechanistic interpretability','AI control','AI alignment']}
urls=[]
monitor=[]
analytics=(root/'analytics/load.js').read_text()
def markdown(text):
    return subprocess.check_output(['pandoc','-f','gfm-raw_html','-t','html5','--mathml'],input=text,text=True)

def render(slug,title,desc,content,kind='ProfilePage',published=None,source=None):
    home=slug=='index'
    link='' if home else 'index.html'
    url=base+('' if home else slug+'.html')
    urls.append(url)
    monitor.append(dict(title=title,url=url,check=url+'?monitor=dot'))
    preview='cards/'+slug+'.png'
    card(root/preview,title,'AI safety research' if home else 'Writing' if published else 'Research')
    schema={'@context':'https://schema.org','@type':kind,'url':url,'name':title,'description':desc,'image':base+preview}
    if home:
        schema['mainEntity']=person
    else:
        schema.update(headline=title,author=person,mainEntityOfPage=url)
    if slug in series.SLUGS:
        schema.update(datePublished=published.isoformat(),isBasedOn=source,
                      position=series.SLUGS.index(slug)+1,
                      isPartOf={'@type':'CreativeWorkSeries','name':'Competitive AI Safety','url':base+series.ROOT+'.html'})
    elif published:
        schema.update(datePublished=published.isoformat(),sameAs=source)
    data=json.dumps(schema,ensure_ascii=False).replace('<',r'\u003c')
    heading=e(title+' · '+author)
    desc=e(desc)
    typ='website' if home else 'article'
    alternate='' if home else f'<link rel="alternate" type="text/markdown" href="{base}markdown/{slug}.md">'
    verification='<meta name="google-site-verification" content="4bddDwLI67MOTI1xbju8bpLtYBWMtCNzGMRa2L_HMjs" />' if home else ''
    redirect=''
    if slug==series.ROOT:
        targets=json.dumps({k:series.SLUGS[i]+'.html' for k,i in series.LEGACY.items()})
        redirect=f"""<script>
        const targets={targets};
        const fragment=location.hash.slice(1);
        if(Object.hasOwn(targets,fragment)) location.replace(targets[fragment]+location.search+(fragment.startsWith('section-')?'':location.hash));
        </script>"""
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading}</title>{redirect}{verification}
<meta name="description" content="{desc}"><meta name="author" content="{author}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Patrick O’Donnell · Writing" href="{base}feed.xml">{alternate}
<meta property="og:type" content="{typ}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{heading}"><meta property="og:description" content="{desc}">
<meta property="og:image" content="{base}{preview}"><meta property="og:image:alt" content="{heading}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:creator" content="@patrick0d">
<script type="application/ld+json">{data}</script>
<link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css"><script src="site.js" defer></script></head>
<body><header><a class="logo" href="index.html" aria-label="Patrick O’Donnell home"><img width="39" height="39" src="mark.svg" alt=""></a><nav><a href="{link}#writing">Writing</a><a href="{link}#research">Research</a><a href="{link}#about">About</a><button id="mode" aria-label="Toggle dark mode"><svg viewBox="0 0 24 24"><path d="M21 14a9.3 9.3 0 0 1-11-11A9.3 9.3 0 1 0 21 14Z"/></svg></button></nav></header>
<main>{content}</main><footer>© Patrick O’Donnell <a href="analytics/">Privacy</a><a href="#">Back to top ↑</a></footer>
<script>{analytics}</script>
</body></html>'''
    (root/(slug+'.html')).write_text(page)
(root/'markdown').mkdir(exist_ok=True)
def plain(slug,title,desc,body):
    (root/'markdown'/(slug+'.md')).write_text(f'# {title}\n\nBy [{author}]({base}) · [Web version]({base}{slug}.html)\n\n{desc}\n\n'+body.replace('](images/',']('+base+'images/'))

entries=[]
for f in (root/'reports').glob('*.md'):
    title,by,source,body=f.read_text().split('\n\n',3)
    title=title[2:].replace("'","’")
    d=date.fromisoformat(by[-10:])
    url=source.split('](')[1].split(')')[0]
    body=re.sub(r'(!\[.*?\]\()(https://[^)]+)\)',lambda m:m[1]+'images/'+m[2].split('/')[-1]+')' if (root/'images'/m[2].split('/')[-1]).exists() else m[0],body)
    if f.stem==series.ROOT:
        series_title=title
        for slug,part_title,part in zip(series.SLUGS,series.TITLES,series.split_essay(body)):
            entries.append((d,slug,part_title,url,part))
    else:
        entries.append((d,f.stem,title,url,body))
entries.sort(key=lambda item:item[0],reverse=True)
titles={slug:title for _,slug,title,_,_ in entries}
feed=ET.Element('rss',version='2.0')
channel=ET.SubElement(feed,'channel')
def elements(node,**fields):
    for name,value in fields.items():
        ET.SubElement(node,name).text=value
elements(channel,title=author+' · AI safety research',link=base,description=bio,language='en')
ET.SubElement(channel,'{http://www.w3.org/2005/Atom}link',href=base+'feed.xml',rel='self',type='application/rss+xml')
index=['# '+author,'> '+bio,'## Writing']
def listing(slug,title,desc):
    return f'- [{title}]({base}{slug}.html) — {desc} [Markdown]({base}markdown/{slug}.md)'
rows=''
for d,slug,title,url,body in entries:
    nav=mdnav=''
    row_title=title
    desc=summaries.get(slug,title)
    if slug in series.SLUGS:
        number=series.SLUGS.index(slug)+1
        nav=series.navigation(slug,series.TITLES)
        mdnav=' · '.join(f'[Part {i}]({base}{name}.html)' for i,name in enumerate(series.SLUGS,1))
        mdnav='Competitive AI Safety · '+mdnav
        desc=series.DESCRIPTIONS[number-1]
        row_title=series_title


    stamp=d.strftime('%d %b %Y')
    href=base+slug+'.html'
    elements(ET.SubElement(channel,'item'),title=(f'Competitive AI Safety, Part {number} — {title}' if nav else title),link=href,guid=href,description=desc,pubDate=d.strftime('%a, %d %b %Y 00:00:00 GMT'))
    index.append(listing(slug,title,desc))
    md_body=(mdnav+'\n\n'+body+'\n'+mdnav+'\n') if nav else body
    plain(slug,title,desc,f'{d} · [Original on LessWrong]({url})\n\n'+md_body)
    if slug not in series.SLUGS[1:]:
        note='<small>Three-part series</small>' if nav else ''
        rows+=f'<a class="row" href="{slug}.html"><time datetime="{d}">{stamp}</time><span>{e(row_title)}{note}</span><b>→</b></a>'
    related=''.join(f' · <a href="{k}.html">{t} project</a>' for k,(t,parent,*_) in projects.items() if parent==slug or (parent==series.ROOT and nav))
    prose=markdown(body)
    if nav:
        prose=re.sub(r'(</?h)1\b',r'\g<1>2',prose)
    elif '<h1 ' in prose or '<h1>' in prose:
        prose=re.sub(r'(</?h)([1-5])\b',lambda m:m[1]+str(int(m[2])+1),prose)
    render(slug,title,desc,f'''<article><a href="index.html#writing">← Writing</a>{nav}<h1>{e(title)}</h1>
    <div class="by"><a rel="author" href="index.html#about">{author}</a> · <time datetime="{d}">{stamp}</time> · <a href="{url}">LessWrong ↗</a>{related}</div>
    <p class="summary">{e(desc)}</p>{prose}{nav or '<hr>'}<div class="by"><a href="{url}">Discuss on LessWrong ↗</a> · <a href="markdown/{slug}.md">Markdown</a></div></article>''','BlogPosting',d,url)
index.append('## Research')
research=''
for slug,(title,parent,desc,body) in projects.items():
    if parent==series.ROOT:
        parent=series.SLUGS[1]
    index.append(listing(slug,title,desc))
    plain(slug,title,desc,body+f'\n\n[{titles[parent]}]({base}{parent}.html)\n')
    render(slug,title,desc,f'''<article><a href="index.html#research">← Research</a><h1>{title}</h1>
    <div class="by"><a href="index.html#about">{author}</a> · <a href="markdown/{slug}.md">Markdown</a></div>
    <p class="summary">{desc}</p>{markdown(body)}<hr><div class="label">Related article</div><a href="{parent}.html">{e(titles[parent])} →</a></article>''','TechArticle')
    research+=f'<a class="row" href="{slug}.html"><time>Project</time><span>{title}<small>{desc}</small></span><b>→</b></a>'
render('index','AI safety research',bio,f'''
<div class="hero"><div class="intro"><div class="label">AI safety research</div>
<h1>Patrick O’Donnell</h1>
<p>I’m an independent researcher working on mechanistic interpretability, AI control and alignment. I lead an AI team in finance and previously worked as a physicist.</p>
<div class="links"><a href="https://github.com/patrickod32">GitHub ↗</a><a href="https://www.lesswrong.com/users/patrick0d">LessWrong ↗</a><a rel="me" href="https://x.com/patrick0d">X ↗</a><a href="feed.xml">RSS</a></div></div>
<figure title="Logistic map · Click to pause or resume"><button id="play" aria-label="Pause animation"><canvas aria-label="Logistic map showing period doubling into chaos"></canvas></button></figure></div>
<section id="writing"><h2>Writing</h2>{rows}</section>
<section id="research"><h2>Research</h2>
{research}</section>
<section id="about"><h2>About</h2><p>I study how language models learn. I read pretraining reports looking for techniques I can adapt to understand and monitor model behaviour.</p><p>My background spans quantitative development, full-stack engineering and AI architecture in finance. As a physicist, I worked on nanotechnology and lithography.</p></section>''')
ET.ElementTree(feed).write(root/'feed.xml',encoding='utf-8',xml_declaration=True)
sitemap=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for url in sorted(urls):
    elements(ET.SubElement(sitemap,'url'),loc=url)
ET.ElementTree(sitemap).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(root/'llms.txt').write_text('\n\n'.join(index)+'\n')
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {base}sitemap.xml\n')

import hashlib
for item in monitor:
    path=item['url'][len(base):] or 'index.html'
    item['sha256']=hashlib.sha256((root/path).read_bytes()).hexdigest()
(root/'monitor.json').write_text(json.dumps({'site':base,'pages':monitor},indent=2,ensure_ascii=False)+'\n')
