# Memory Tree

English | **[简体中文](README.zh-CN.md)** | **[繁體中文](README.zh-TW.md)**

![Memory Tree — a solitary tree ringed by golden light at night](assets/cover.jpg)

**A scene-oriented memory architecture with an experience feedback loop for AI agents** — grow your agent's long-term memory like a tree: it gets smarter with every task, instead of cramming everything into one md file and fishing through it every time.

## The Problem

The common pattern for agent memory is one big file (e.g. `MEMORY.md`) injected into context every turn:

- It fills up fast, eating your token budget
- Everything is mixed together — finding anything is needle-in-a-haystack
- Experience has nowhere to settle — it evaporates after each task, and you start from zero forever
- Self-growing agents write back after every task — a flat file is a slow-motion pileup: an invisible context bomb, with drifting answer quality

**Memory Tree** answers with: layered index vs. content, experiences filed by scene, and every task feeding lessons back to its own route.

**Measured result from the first real migration (our own memory): `MEMORY.md` **13.6KB → 1.9KB (-86%)** per-turn injection cost; split into 11 files, zero entries lost, every file under the 3KB threshold — **chaos (scene filing), growth (threshold splitting), token cost (index injection), all solved at once**.

Second measured migration (Hermes, a self-growing agent): its learning loop kept producing memory, and the flat root had become an invisible context bomb. After tree-ification the root dropped **6,171B → 3,040B (-51%)** while the node count grew to 17 `mem-*` files — **growth moved out to the branches; the root got slimmer and cleaner**. Growth = growing branches, not stuffing the same trunk thicker — and the pain point turns into a huge advantage: every task feeds lessons back into its own route, so the tree compounds. The more you use it, the smarter it gets.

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

**Condensation & distillation (2026-12-16)**: when a branch exceeds three leaves → distill automatically, without asking — discard every run's input variables and outputs, promote stable cross-run process & architecture into an SOP, and leave only a one-line scorecard on the leaf; subsequent runs just follow the SOP, and run content never enters the tree again.

## Why It Fits Hermes Agent — Memory Tree × Skill Tree

Hermes Agent already runs a learning loop: after a complex task it grows skills by itself, updates those skills in place when reality disagrees, and feeds every task's lessons back into memory. Memory Tree is the shape layer that keeps this loop from fattening:

1. **Routing beats hoarding** — the root index stays one screen; growth means adding a branch, not thickening the same file. Every session injects O(1), not O(n).
2. **Threshold splitting is garbage collection** — no file ever exceeds ~50 lines / ~5KB; it splits one level down with a one-line pointer in the parent.
3. **The write gate is the quality filter** — only [decided] + [verified] entries enter; most memory "bombs" are made of noise, not volume.

Measured on our own tree (second architecture revision, 2026-12): root `MEMORY.md` **6.2KB → 3.0KB (-51%)** while node files grew **0 → 17** — the tree grew a full circle and the root lost half its weight. The growth curve is "add branches, keep the root flat." And the root has its own valve: when it grows heavy again, it splits into sub-roots by the same rule (one-line pointer left behind) — the slimming cycle repeats recursively, so flat-at-the-root holds at any scale.

The skill tree completes the fit: skills are the executable layer, the memory tree is the index/knowledge layer, and Hermes grows both — experience auto-settles into scene nodes, reusable flows crystallize into skills, and both obey the same shape rules (one-way reading, split thresholds, write gates). Division of labor in one line: **Hermes is the crew that grows; the tree is the building code that keeps it from fattening.** Agents without a built-in loop (e.g. Codex CLI) can bolt this tree on as the renovation crew — same rules, same shape.

Two residual risks, handled honestly: index-line drift (fixed by reviewing the index line while writing — inspection cost folds into every write) and stale decisions (a superseded decision is replaced by its revision, the lesson stays in the live rule as a negative clause, and the original line is removed — the tree stores routes, not history; history lives in version control and backup files).

## Quick Start

1. Install the skill: put `SKILL.md` (Chinese) or `SKILL.en.md` (English) into your agent's skills directory (Hermes = `~/.hermes/skills/memory-tree/`; Claude Code / Cursor users → the matching instructions/rules file or skill loader) so the agent reads these rules on memory-related tasks
2. Copy `templates/MEMORY.md.template` as `MEMORY.md` in your memory directory; fill in your iron rules
3. For each scene you identify, create `mem-skill-<scene>.md` (template: `templates/mem-skill-scene.md.template` — replace the placeholder with your actual scene name), and add one index line to MEMORY.md
4. Every task after: check index → read node → execute → write feedback back
5. When a file exceeds ~50 lines / ~5KB, split one level down (sub-branch); leave a one-line pointer in the parent
6. See `examples/` — 3 representative files from a real, de-identified 28-file tree; validate any tree with `python3 scripts/check_memory_tree.py <dir>`
6. Periodic review: oversized files, memory-vs-skill duplicates, stale values, dead entries

## Design Decisions at a Glance

| Topic | Decision |
|---|---|
| Leaf forms | one-line entry OR leaf file (full SOP) |
| Entry qualification | only [decided] + [verified]; assumptions stay out |
| Cold start | search community solutions first, write back after execution |
| Duplicates across branches | don't merge — each branch keeps its own context |
| Freshness | loop-as-metabolism + node header metadata (`last_verified` + optional `freshness_days` / `depends_on` reverse lookup; > threshold → WARN; 2026-12-16) |
| Node retirement | `[DEPRECATED: reason -> replacement/date]` tags exit routing and grep retrieval (history kept, no participation; checker hints prune after 30 days; 2026-12-17) |
| Three-layer architecture | experience (`experiences/EXP-*` sidecar records, both outcomes, outside routing) → knowledge (SOPs with `maturity` + `experience_refs`, ≥3 independent successes + manual confirm to VERIFIED_SOP) → wisdom (`wisdom/WIS-*` cross-branch cards, 4 fields, dual-key index; I hints/depends_on feed a candidate pool only; 2 cross-domain successes + 1 boundary check to VALIDATED; source retirement forces card re-review; benchmark scores never count as promotion evidence; 2026-12-17) |
| Retrieval | pure tree routing as the main path + local grep fallback when routing misses (2026-12-16) — searches body plus header `keywords`/`aliases` (synonym bridge for semantic gaps); no cross-linking / vectors |
| Path reading | one-way, each layer read exactly once on the way down — no re-reading |
| Naming | dual prefixes: sub-branch `mem-skill-<scene>-<subtopic>.md`, leaf `mem-leaf-<scene>-<leaf>.md` — filenames self-declare their role |
| Rule layering | mount each rule at the highest scope where it applies — root = cross-scene, branch = scene, leaf = leaf-specific; wrong layer = architecture bug |
| Split threshold | >~50 lines / ~5KB → split one level down, unlimited depth |

## Compatibility

Designed for [Hermes Agent](https://hermes-agent.nousresearch.com/docs)'s memory mechanism (`MEMORY.md` injected every turn, child files loaded on demand, skills directory). The core principles are scene-agnostic and portable to any "index injection + on-demand loading" memory system — including Claude Code's `CLAUDE.md`, Cursor's rules, `AGENTS.md`-style agent instruction files, and long-term memory in any LLM agent framework.

SKILL.md is the Chinese (zh-TW) executable version proven in a live Hermes environment; the English version is at [SKILL.en.md](SKILL.en.md). Chinese docs: [README.zh-TW.md](README.zh-TW.md).

## License

MIT
