import subprocess, textwrap, html
from pathlib import Path

def card(path, title, label):
    path.parent.mkdir(exist_ok=True)
    lines=textwrap.wrap(title, 31)
    size=65 if len(lines)<3 else 55
    words=''.join(f'<text x="80" y="{302-(len(lines)-1)*36+i*73}" font-size="{size}" font-family="Georgia">{html.escape(s)}</text>' for i,s in enumerate(lines))
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
    <rect width="1200" height="630" fill="#fdfcf9"/>
    <g font-family="Arial" fill="#1e2530">
    <text x="80" y="100" font-size="25" letter-spacing="3" fill="#2855c6">{label.upper()}</text>
    {words}<path d="M80 482H1120" stroke="#cacaca"/>
    <text x="80" y="556" font-size="32">Patrick O’Donnell</text>
    <text x="1120" y="556" text-anchor="end" font-size="27" fill="#2855c6">patrickodonnell.ie</text>
    <g transform="translate(1040,50) scale(2)" fill="none" stroke="#325ce1" stroke-width="2.8" stroke-linecap="round">{Path(__file__).with_name('mark.svg').read_text().split('round">')[1].split('</svg>')[0]}</g></g></svg>'''
    subprocess.run(['rsvg-convert','-o',str(path)],input=svg.encode(),check=True)
