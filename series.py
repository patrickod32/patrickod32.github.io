import re
from html import escape

ROOT = 'competitive-ai-safety'
SLUGS = (ROOT, ROOT+'-part-2', ROOT+'-part-3')

def split_essay(body):
    sections = list(re.finditer(r'^Section ([123]): (.+)\n=+\n', body, re.M))
    if [m[1] for m in sections] != ['1','2','3']:
        raise ValueError('Expected three numbered Competitive AI Safety sections')
    intro = body[:sections[0].start()]
    stops = [m.start() for m in sections[1:]] + [len(body)]
    return [(intro if i == 0 else '') + body[m.end():stop].strip()+'\n'
            for i,(m,stop) in enumerate(zip(sections,stops))]

def navigation(current, titles):
    links = []
    for i,(slug,title) in enumerate(zip(SLUGS,titles),1):
        active = ' aria-current="page"' if current == slug else ''
        links.append(f'<a href="{slug}.html" title="{escape(title)}"{active}>Part {i}</a>')
    return ('<nav class="parts" aria-label="Competitive AI Safety parts">'
            '<span class="series-name">Competitive AI Safety</span>' + ''.join(links) + '</nav>')

TITLES = ('Competitive AI safety',
          'Technical walkthrough of seq2feature - BlueDot AI Safety project submission',
          'Local AI agents for safety research')
DESCRIPTIONS = (
    'How could a shared target help AI safety researchers build on each other’s work? I draw lessons from the Parameter Golf challenge.',
    'I trained a 5.3 MB text-only probe to predict Gemma 2 9B sparse autoencoder features. Here’s how I scored, compressed and tested it.',
    'I used Claude Code to write training code and analyse results. I explore a third role for local agents in monitoring other agents’ actions.',
)

# Public fragment links from the original single-page article.
LEGACY = {
    'section-2-technical-walkthrough-of-seq2feature---bluedot-ai-safety-project-submission': 1,
    'approach': 1,
    'the-training-pipeline': 1,
    'scoring': 1,
    'corpus': 1,
    'architecture-and-code-golf': 1,
    'compression-session': 1,
    'analysis-of-scoring-and-failure-cases': 1,
    'ood-analysis-of-probe': 1,
    'probe-limits': 1,
    'cot-as-a-safety-valve': 1,
    'flashpoints': 1,
    'section-3-local-ai-agents-for-safety-research': 2,
    'the-three-roles-of-claude-in-this-project---coder-lab-partner-and-sentry': 2,
    'scalable-monitorability-of-agents': 2,
    'what-we-have-achieved': 2,
    'appendix-and-acknowledgements': 2,
}
