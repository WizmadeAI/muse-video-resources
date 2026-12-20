import json
from pathlib import Path
root=Path(__file__).parents[1]
rows=[json.loads(x) for x in (root/'data/repos.jsonl').read_text().splitlines()]
rows.sort(key=lambda x:(-int(x['stars'] or 0),x['repo'].lower()))
featured=len(rows)
lines=[f'**{len(rows)} curated repositories**','', '| Repository | Focus | Description | Stars | License |','| --- | --- | --- | ---: | --- |']
for r in rows:
 desc=(r.get('description_en') or '').replace('|','/')
 license=r.get('license') or '—'
 lines.append('| [%s](%s) | %s | %s | %s | %s |'%(r['repo'],r['html'],r['category'],desc,r['stars'] or '—',license))
block='\n'.join(lines)
readme=root/'README.md';s=readme.read_text();a='<!-- RESOURCES:START -->';b='<!-- RESOURCES:END -->'
s=s[:s.index(a)+len(a)]+'\n\n'+block+'\n'+s[s.index(b):]
readme.write_text(s)
cat=['# 📋 Meta Muse Video Creator Resources','', '[Home](README.md) · [🚀 Try Wizmade Muse Video](https://wizmade.si/vm/muse-video-2?utm_source=github&utm_medium=repository&utm_campaign=muse_video_resources&ref=muse-video-resources)','',block]
(root/'CATALOG.md').write_text('\n'.join(cat)+'\n')
