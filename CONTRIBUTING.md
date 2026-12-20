# Contributing

This is a curated directory for Meta Muse Video creator resources.

## Add a repository

Add one JSON object per line to `data/repos.jsonl`:

```json
{"repo":"owner/name","category":"Prompts & Skills","description_en":"Short English description.","stars":"123","license":"MIT","html":"https://github.com/owner/name","model_scope":"Meta Muse creator resource; verify upstream compatibility."}
```

Allowed `category` values are `Prompts & Skills`, `Prompt Libraries`, `Workflows & Story Production`, and `Creator Tools`. Only include public repositories that directly support Meta Muse Video creators. Do not add similarly named but unrelated Muse models. Do not add account pools, bypass tools, cracked software, credential abuse, or unsafe distributions.

Run `python3 scripts/build.py` and `python3 scripts/verify.py` before committing. The build script regenerates the homepage resource table and `CATALOG.md` from `data/repos.jsonl`.
