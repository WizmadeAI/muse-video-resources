import json,re
from pathlib import Path
root=Path(__file__).parents[1]
rows=[json.loads(x) for x in (root/'data/repos.jsonl').read_text().splitlines()]
assert len(rows)==len({x['repo'].lower() for x in rows})
assert all(x['html'].startswith('https://github.com/') for x in rows)
assert 'wizmade.si/vm/muse-video-2' in (root/'README.md').read_text()
print('OK',len(rows),'精选仓库')
