from pathlib import Path
import json
from plan import plan
base=Path(__file__).resolve().parent
story=[s.split('|') for s in (base/'story.txt').read_text().splitlines()]
sources=json.loads((base/'sources.json').read_text())
for row in story:
    assert len(row)==6
    row[5]=row[5].split()
    assert all(k in sources for k in row[5])
html=(base/'template.html').read_text()
for token,value in [('STORY_DATA',story),('SOURCES_DATA',sources),('PLAN_DATA',[plan(i) for i in range(len(story))])]:
    html=html.replace(token,json.dumps(value,ensure_ascii=False))
(base/'index.html').write_text(html)

if (base/"docs").is_dir():
    (base/"docs"/"index.html").write_text(html.replace('<html lang="en">', '<html lang="en" data-pages="true">', 1))
