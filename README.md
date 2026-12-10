# Memory Tree

**[English](README.md) | 繁體中文**

**A scene-oriented memory architecture with an experience feedback loop for AI agents** — grow your agent's long-term memory like a tree: it gets smarter with every task, instead of cramming everything into one md file and fishing through it every time.

中文：場景導向的 AI 記憶架構＋經驗回饋閉環——讓 AI 助手的長期記憶像一棵樹生長：接任務先認場景（樹根），順著路線找方法（樹枝），摘取執行方案（樹葉），做完把經驗寫回同一條路線。

## The Problem

The common pattern for agent memory is one big file (e.g. `MEMORY.md`) injected into context every turn:

- It fills up fast, eating your token budget
- Everything is mixed together — finding anything is needle-in-a-haystack
- Experience has nowhere to settle — it evaporates after each task, and you start from zero forever

**Memory Tree** answers with: layered index vs. content, experiences filed by scene, and every task feeding lessons back to its own route.

Measured result from the first real migration (our own memory): `MEMORY.md` **13.6KB → 1.9KB (-86%)** per-turn injection cost; split into 10 files with the largest at 4.3KB and zero entries lost; no file ever exceeds the 3KB threshold again — **chaos (scene filing), growth (threshold splitting), token cost (index injection), all solved at once**.

## Tree Structure

```
Root (what to do = scene)             <- MEMORY.md index, injected every turn
└── Branch (how it's done = route)     <- mem-skill-<scene>.md, read on demand
    ├── Leaf: one-line entry           <- small lessons / pitfalls / pointers
    ├── Leaf: leaf file                <- full execution plan (SOP, skill usage)
    └── Sub-branches (unlimited)       <- split when large enough, no depth limit
```

**Routing always goes coarse → fine**: identify the root → follow the branch → pick the leaf.
**Feedback after every task**: new experience settles back onto the same route — next time you start from a better path, and it compounds.

## Three Shape Constraints

1. **Branches branch indefinitely** — depth follows scale, no preset limit
2. **Parent-child stay on the same lineage** — semantics must connect; a broken link means "the leaf can't be found"
3. **Breadth first, branch only when unique** — generic entries stay at the upper layer; only truly unique content opens a new branch. Avoid fragmentation = avoid waste

## The Experience Feedback Loop

```
Task arrives → identify root (scene index)
   ↓
Execute → follow branch (framework + mounted skills + workflow)
   ↓
No leaf? → Cold start: search the community's solutions first → execute
   ↓
Done → write back to the same route (only [decided] + [verified] enter the tree)
   ↓
Next similar task → start from the better path → smarter every time
```

- **Two-tier quality gate**: only [decided] (explicitly stated by the user) and [verified] (executed and validated) experiences enter the tree — unverified assumptions don't
- **External knowledge internalized**: solutions found online get written back only after surviving real execution — the tree grows on two engines: your own scars + community wisdom
- **The loop is the metabolism**: skills in active use update themselves — no separate freshness management needed

## Quick Start

1. Copy `templates/MEMORY.md.template` as `MEMORY.md` in your memory directory; fill in your iron rules
2. For each scene you identify, create `mem-skill-<scene>.md` (template: `templates/mem-skill-<scene>.md.template`), and add one index line to MEMORY.md
3. Every task after: check index → read node → execute → write feedback back
4. When a file exceeds ~50 lines / 3KB, split one level down (sub-branch); leave a one-line pointer in the parent
5. Periodic review: oversized files, memory-vs-skill duplicates, stale values, dead entries

## Design Decisions at a Glance

| Topic | Decision |
|---|---|
| Leaf forms | one-line entry OR leaf file (full SOP) |
| Entry qualification | only [decided] + [verified]; assumptions stay out |
| Cold start | search community solutions first, write back after execution |
| Duplicates across branches | don't merge — each branch keeps its own context |
| Freshness | none needed — the loop is the metabolism |
| Retrieval | pure tree routing, no cross-linking |
| Split threshold | >~50 lines / 3KB → split one level down, unlimited depth |

## Compatibility

Designed for [Hermes Agent](https://hermes-agent.nousresearch.com/docs)'s memory mechanism (`MEMORY.md` injected every turn, child files loaded on demand, skills directory). The core principles are scene-agnostic and portable to any "index injection + on-demand loading" memory system — including Claude Code's `CLAUDE.md`, Cursor's rules, `AGENTS.md`-style agent instruction files, and long-term memory in any LLM agent framework.

SKILL.md is the Chinese (zh-TW) executable version proven in a live Hermes environment; the English version is at [SKILL.en.md](SKILL.en.md). Chinese docs: [README.zh-TW.md](README.zh-TW.md).

## Keywords

`agent memory` · `long-term memory` · `persistent memory` · `memory management` · `memory architecture` · `memory tree` · `hierarchical memory` · `memory file too large` · `memory bloat` · `context window` · `context management` · `context engineering` · `token optimization` · `reduce token cost` · `MEMORY.md` · `CLAUDE.md` · `Cursor rules` · `AGENTS.md` · `system prompt` · `AI agent` · `LLM agent` · `coding agent` · `agent skills` · `self-improving agent` · `experience loop` · `feedback loop` · `knowledge base` · `memory organization` · `AI 記憶` · `長期記憶` · `上下文管理` · `記憶檔` · `省 token` · `記憶樹`

## License

MIT
