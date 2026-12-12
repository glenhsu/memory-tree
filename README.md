# Memory Tree

English | **[简体中文](README.zh-CN.md)** | **[繁體中文](README.zh-TW.md)**

![Memory Tree — a solitary tree ringed by golden light at night](assets/cover.jpg)

**A scene-oriented memory architecture with an experience feedback loop for AI agents** — grow your agent's long-term memory like a tree: it gets smarter with every task, instead of cramming everything into one md file and fishing through it every time.

## The Problem

The common pattern for agent memory is one big file (e.g. `MEMORY.md`) injected into context every turn:

- It fills up fast, eating your token budget
- Everything is mixed together — finding anything is needle-in-a-haystack
- Experience has nowhere to settle — it evaporates after each task, and you start from zero forever

**Memory Tree** answers with: layered index vs. content, experiences filed by scene, and every task feeding lessons back to its own route.

Measured result from the first real migration (our own memory): `MEMORY.md` **13.6KB → 1.9KB (-86%)** per-turn injection cost; split into 11 files, zero entries lost, every file under the 3KB threshold — **chaos (scene filing), growth (threshold splitting), token cost (index injection), all solved at once**.

## Tree Structure

```
Root layer 1 (main index)             <- MEMORY.md, injected every turn
└── Root layer 2 (big scene)           <- big scenes grow sub-roots, roots of roots hold
    └── Branch (route)                 <- mem-skill-<scene>.md, read once on the way down
        └── Sub-branches (unlimited)   <- depth follows complexity
            └── Leaf (terminus)        <- the execution plan: repeatable, single layer
```

**Routing always goes coarse → fine**: identify the root → follow the branch → pick the leaf. Read each layer exactly once — by the time you reach the leaf, upper layers are already in context, never read back up. The whole decision path is small files: read cost = path length × small file. That's human-like hierarchical thinking: recognize the category → narrow down → act.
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

## Three-Stage Evolution: Experience → Knowledge → Wisdom

The tree sits on top of the language model to form the agent's brain — model as reasoning cortex (frozen weights), tree as the growing memory layer, feedback loop as the cognition cycle. Routing goes coarse → fine; evolution settles bottom-up:

1. **Experience** accumulates in leaves — every task's decided + verified entries
2. **Knowledge** distills into branches — ≥ 3 same-domain verified entries trigger induction, with evidence backtrace; [usable] only after one successful application
3. **Wisdom** condenses into roots — cross-scene judgment principles (stage 3 reserved)

The lifeline is the write gate: bad experience compounds too — only verified facts enter, distillation traces back to evidence, wisdom earns its place through application.

## Quick Start

1. Install the skill: put `SKILL.md` (Chinese) or `SKILL.en.md` (English) into your agent's skills directory (Hermes = `~/.hermes/skills/memory-tree/`; Claude Code / Cursor users → the matching instructions/rules file or skill loader) so the agent reads these rules on memory-related tasks
2. Copy `templates/MEMORY.md.template` as `MEMORY.md` in your memory directory; fill in your iron rules
3. For each scene you identify, create `mem-skill-<scene>.md` (template: `templates/mem-skill-scene.md.template` — replace the placeholder with your actual scene name), and add one index line to MEMORY.md
4. Every task after: check index → read node → execute → write feedback back
5. When a file exceeds ~50 lines / 3KB, split one level down (sub-branch); leave a one-line pointer in the parent
6. Periodic review: oversized files, memory-vs-skill duplicates, stale values, dead entries

## Design Decisions at a Glance

| Topic | Decision |
|---|---|
| Leaf forms | one-line entry OR leaf file (full SOP) |
| Entry qualification | only [decided] + [verified]; assumptions stay out |
| Cold start | search community solutions first, write back after execution |
| Duplicates across branches | don't merge — each branch keeps its own context |
| Freshness | none needed — the loop is the metabolism |
| Retrieval | pure tree routing, no cross-linking |
| Path reading | one-way, each layer read exactly once on the way down — no re-reading |
| Naming | dual prefixes: sub-branch `mem-skill-<scene>-<subtopic>.md`, leaf `mem-leaf-<scene>-<leaf>.md` — filenames self-declare their role |
| Split threshold | >~50 lines / 3KB → split one level down, unlimited depth |

## Compatibility

Designed for [Hermes Agent](https://hermes-agent.nousresearch.com/docs)'s memory mechanism (`MEMORY.md` injected every turn, child files loaded on demand, skills directory). The core principles are scene-agnostic and portable to any "index injection + on-demand loading" memory system — including Claude Code's `CLAUDE.md`, Cursor's rules, `AGENTS.md`-style agent instruction files, and long-term memory in any LLM agent framework.

SKILL.md is the Chinese (zh-TW) executable version proven in a live Hermes environment; the English version is at [SKILL.en.md](SKILL.en.md). Chinese docs: [README.zh-TW.md](README.zh-TW.md).

## License

MIT
