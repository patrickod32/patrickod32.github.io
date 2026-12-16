from pathlib import Path
from datetime import date
import subprocess,re,html
root=Path(__file__).resolve().parent
def render(title,content,home=False):
    link='' if home else 'index.html'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Patrick O’Donnell</title><link rel="icon" href="mark.svg"><link rel="stylesheet" href="style.css"><script src="site.js" defer></script></head>
<body><header><a class="logo" href="index.html" aria-label="Patrick O’Donnell home"><img width="39" height="39" src="mark.svg" alt=""></a><nav><a href="{link}#writing">Writing</a><a href="{link}#research">Research</a><a href="{link}#about">About</a><button id="mode" aria-label="Toggle dark mode"><svg viewBox="0 0 24 24"><path d="M21 14a9.3 9.3 0 0 1-11-11A9.3 9.3 0 1 0 21 14Z"/></svg></button></nav></header>
<main>{content}</main><footer>© Patrick O’Donnell<a href="#">Back to top ↑</a></footer></body></html>'''
posts=[]
for f in (root/'reports').glob('*.md'):
    title,by,source,body=f.read_text().split('\n\n',3)
    title=title[2:].replace("'","’")
    d=date.fromisoformat(by[-10:])
    url=source.split('](')[1].split(')')[0]
    body=re.sub(r'(!\[.*?\]\()(https://[^)]+)\)',lambda m:m[1]+'images/'+m[2].split('/')[-1]+')' if (root/'images'/m[2].split('/')[-1]).exists() else m[0],body)
    body=subprocess.check_output(['pandoc','-f','gfm-raw_html','-t','html5','--mathml','--shift-heading-level-by=1'],input=body,text=True)
    name=f.stem+'.html'
    stamp=d.strftime('%d %b %Y')
    posts.append((d,f'<a class="row" href="{name}"><time>{stamp}</time><span>{html.escape(title)}</span><b>→</b></a>'))
    (root/name).write_text(render(title,f'''<article><a href="index.html#writing">← Writing</a><h1>{html.escape(title)}</h1><div class="by">{stamp} · <a href="{url}">Original on LessWrong ↗</a></div>{body}<hr><a href="{url}">Join the discussion on LessWrong ↗</a></article>'''))
rows=''.join(s for d,s in sorted(posts,reverse=True))
(root/'index.html').write_text(render('AI safety research',f'''
<div class="hero"><div class="intro"><div class="label">AI safety research</div>
<h1>Patrick O’Donnell</h1>
<p>I’m an independent researcher working on mechanistic interpretability, AI control and alignment. I lead an AI team in finance and previously worked as a physicist.</p>
<div class="links"><a href="https://github.com/patrickod32">GitHub ↗</a><a href="https://www.lesswrong.com/users/patrick0d">LessWrong ↗</a></div></div>
<figure title="Logistic map · Click to pause or resume"><button id="play" aria-label="Pause animation"><canvas aria-label="Logistic map showing period doubling into chaos"></canvas></button></figure></div>
<section id="writing"><h2>Writing</h2>{rows}</section>
<section id="research"><h2>Research</h2>
<a class="row" href="https://github.com/patrickod32/seq2feature"><time>Code</time><span>seq2feature<small>I distilled a 20 GB sparse autoencoder pipeline into a 5.3 MB probe that detects 2,000 concepts in text.</small></span><b>↗</b></a>
<a class="row" href="https://github.com/patrickod32/landed_writes"><time>Paper + code</time><span>Landed Writes<small>Which of an agent’s edits survive in the final output? I track who wrote what to measure each agent’s contribution.</small></span><b>↗</b></a></section>
<section id="about"><h2>About</h2><p>I study how language models learn. I read pretraining reports looking for techniques I can adapt to understand and monitor model behaviour.</p><p>My background spans quantitative development, full-stack engineering and AI architecture in finance. As a physicist, I worked on nanotechnology and lithography.</p></section>''',True))
