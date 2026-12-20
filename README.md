# 🎬 Meta Muse Video Creator Resources

<p align="center">
  <strong>A practical, low-noise directory for Meta Muse Video creators</strong><br>
  <sub>✨ Prompts · 🧩 Skills · 🎞️ Workflows · 🎭 Story Production · 🛠️ Creator Tools</sub>
</p>

<p align="center">
  <a href="https://wizmade.si/vm/muse-video-2?utm_source=github&utm_medium=repository&utm_campaign=muse_video_resources&ref=muse-video-resources"><strong>🚀 Try Wizmade Muse Video</strong></a>
</p>

<p align="center">
  <a href="#-all-resources">📚 All resources</a> ·
  <a href="CATALOG.md">📋 Table view</a> ·
  <a href="README.zh-CN.md">🇨🇳 简体中文</a> ·
  <a href="README.ja.md">🇯🇵 日本語</a> ·
  <a href="README.ko.md">🇰🇷 한국어</a> ·
  <a href="README.es.md">🇪🇸 Español</a> ·
  <a href="README.pt-BR.md">🇧🇷 Português</a>
</p>

---

## ✨ What this is

A focused directory of public GitHub repositories for creators using **Meta Muse Video**. It collects practical prompt systems, creator Skills, repeatable workflows, story-production helpers, and supporting tools.

The collection is intentionally compact. Every resource is visible on this page, so you can scan the full set without navigating through empty categories.

> 💡 This is an independent resource directory for the [Wizmade Muse Video](https://wizmade.si/vm/muse-video-2?utm_source=github&utm_medium=repository&utm_campaign=muse_video_resources&ref=muse-video-resources) workflow. It is not an official Meta repository and does not redistribute upstream code or media.

## 📚 All resources

<!-- RESOURCES:START -->

**13 curated repositories**

| Repository | Focus | Description | Stars | License |
| --- | --- | --- | ---: | --- |
| [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill) | Prompts & Skills | Reusable Muse prompt systems and creator Skills. | 974 | MIT |
| [museaigen/awesome-muse-prompts](https://github.com/museaigen/awesome-muse-prompts) | Prompt Libraries | Public Muse prompt libraries and production examples. | 930 | MIT |
| [apimodels/muse-video-prompts](https://github.com/apimodels/muse-video-prompts) | Prompt Libraries | Public Muse prompt libraries and production examples. | 844 | CC-BY-4.0 |
| [LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) | Prompts & Skills | Reusable Muse prompt systems and creator Skills. | 533 | MIT |
| [sonlovinbot-team/Muse-animated-short-film](https://github.com/sonlovinbot-team/Muse-animated-short-film) | Workflows & Story Production | Stick-figure, hand-drawn and animated short-film workflows. | 381 | MIT |
| [CryptoYuyyy02/stickman-video-director](https://github.com/CryptoYuyyy02/stickman-video-director) | Workflows & Story Production | Stick-figure, hand-drawn and animated short-film workflows. | 281 | NOASSERTION |
| [bynne2602/museflow](https://github.com/bynne2602/museflow) | Workflows & Story Production | ComfyUI, node graphs, virtual crews and long-form pipelines. | 168 | GPL-2.0 |
| [Frio99/muse-ugc-skills](https://github.com/Frio99/muse-ugc-skills) | Prompts & Skills | Reusable Muse prompt systems and creator Skills. | 166 | MIT |
| [benjiyaya/Muse-Studio](https://github.com/benjiyaya/Muse-Studio) | Creator Tools | Creator-facing Muse production workbenches and apps. | 119 | MIT |
| [AJbeckliy/muse-long-video](https://github.com/AJbeckliy/muse-long-video) | Workflows & Story Production | ComfyUI, node graphs, virtual crews and long-form pipelines. | 66 | — |
| [siri2moon/moonreel](https://github.com/siri2moon/moonreel) | Creator Tools | Creator-facing Muse production workbenches and apps. | 60 | MIT |
| [dichenxiang/muse-video-prompt](https://github.com/dichenxiang/muse-video-prompt) | Prompt Libraries | Public Muse prompt libraries and production examples. | 52 | — |
| [imagineVid/Awesome-muse-video-prompts-and-skills](https://github.com/imagineVid/Awesome-muse-video-prompts-and-skills) | Prompts & Skills | Reusable Muse prompt systems and creator Skills. | 33 | NOASSERTION |
<!-- RESOURCES:END -->

## 🧭 How to use this directory

1. Start with a prompt system or Skill if you are learning Muse Video.
2. Use a workflow repository when you need repeatable production or longer stories.
3. Check the upstream README, license, dependencies, and current maintenance before using anything.
4. Use the Wizmade entry point when you want to create with Muse Video directly.

## 🎯 Scope

This directory is specifically for Meta Muse Video creator resources. It excludes unrelated projects that merely use the word “Muse”, including MuseV, MuseTalk, MusePose, and their ComfyUI integrations. It also excludes account pools, bypass tools, cracked software, credential abuse, and other high-risk material.

## ✅ Curation policy

Every entry is checked before publication. Star count is a discovery signal rather than a quality guarantee. If an item cannot be checked or its scope is unclear, it is excluded until it can be reviewed.

## 📄 License and attribution

This is a link-first index. It does not redistribute third-party source code, models, videos, or media. Upstream licenses apply to upstream materials.

If you own an indexed repository and want a correction or removal, open an Issue with the repository URL and the requested change.

## 🧱 Update locally

The source of truth is [`data/repos.jsonl`](data/repos.jsonl). Add one JSON object per repository, then run:

```bash
python3 scripts/build.py
python3 scripts/verify.py
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the record format and review rules.
