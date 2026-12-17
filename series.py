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

def navigation(current, titles, base=None):
    number = SLUGS.index(current) + 1
    links = []
    for i,(slug,title) in enumerate(zip(SLUGS,titles),1):
        if slug == current:
            continue
        if base:
            links.append(f'[Part {i}]({base}{slug}.html)')
        else:
            links.append(f'<a href="{slug}.html" title="{escape(title)}">Part {i}</a>')
    note = (f'This is Part {number} of a three-part series I wrote for my BlueDot Impact Project Sprint submission. '
            f'Read {links[0]} and {links[1]}.')
    return note if base else f'<p class="series-note">{note}</p>'

TITLES = ('Competitive AI Safety',
          'seq2feature: Compressing an SAE into a 5.3 MB Probe',
          'Can Sharing a UI Turn Coding Agents into Collaborators?')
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
