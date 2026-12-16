---
name: memory-tree
description: Memory Tree — scene-oriented memory routing with an experience feedback loop (scene root → route branches, unlimited depth → execution-plan leaves). Three-stage evolution: experience → knowledge → wisdom. Growth means new branches, not a thicker trunk — taming memory blowup in self-growing agents, turning it into a huge advantage: the more you use it, the smarter it gets.
author: glenhsu
metadata:
  hermes:
    tags: [memory, context-management, experience-loop, scene-tree]
    related_skills: [hermes-agent, llm-quality]
license: MIT
---

# Memory Tree

A scene-oriented memory architecture with an experience feedback loop — let an AI assistant's long-term memory grow like a tree: identify the scene first (root), follow the route to find the method (branch), pick this task's execution plan (leaf); after completion, write new experience back to the same route. Smarter with every use, instead of fishing through a memory sea.

## When to Use

- Reorganizing / splitting / restructuring memory files (MEMORY.md, USER.md)
- When MEMORY.md exceeds ~50 lines (or ~5KB), proactively propose a split
- When adding long-term memory: decide which layer and file it belongs to
- After every task: experience feedback filing (step 3 of the loop)
- **Load references only right before executing memory-write operations** (`references/ops-pitfalls.md` — platform-specific pitfalls, saves tokens every turn; `references/publish-checklist.md` when publishing)

## Core Logic: Coarse-to-Fine Routing

> Follow what needs to be done (root), find the branch, then find the leaf (this task's execution plan).

- **Root = what to do (scene)**: analysis / coding / video production / secretary tasks / new scenes — one root per scene
- **Branch = route / framework**: methodology, mounted skills, workflow steps for that scene — "how this kind of thing is usually done"
- **Leaf = this task's execution plan**: concrete entries, pitfalls, decisions — "which experience to follow this time"
- Routing always goes coarse → fine: identify root (one-sentence scene check) → follow branch (framework and skills) → pick leaf (best path for this run)
- **Multi-layer roots (second decree, 2026-12-10)**: the root (scene identification) itself can split into many layers — the main index is layer-1 root; a big scene can grow sub-roots beneath it (e.g. "making videos" → separate roots for tutorial / tech / investing videos), and roots of roots still hold — split when complexity demands, no preset ceiling
- **Leaves are single-layer terminus (second decree, 2026-12-10)**: a leaf is one layer of "what to do" (execution plan, repeatable) — the leaf ends the path; no layers beneath it. An oversized leaf splits into multiple sibling leaves or gets promoted to a sub-branch, but the leaf itself is always the unit of execution
- **One-way path reading, no re-reading (second decree, 2026-12-10)**: when executing, read each layer exactly once — root once → branch once → leaf once; by the time you're at the leaf, upper layers are already in context, **never read back up** — the whole decision path is small files, so read cost = path length × small file. That's human-like hierarchical thinking: recognize the category → narrow down → act
- **Anti-pattern (forbidden)**: a memory sea (one file mixing every category) = a leaf pile with no trunk; every retrieval is a needle-in-a-haystack

### Three Shape Constraints

1. **Roots and branches both branch indefinitely**: branches contain branches, unlimited layers by scale — big scene (coding) → sub-route (game / tooling / web) → grandchild route (framework-specific pitfalls) →… depth follows scale, no preset ceiling (multi-layer roots follow the same rule: main index → big scene → roots of roots)
2. **Parent-child stay on the same lineage**: parent and child layers must be semantically connected and hand off tasks — child files open by referring back to the parent context, and the parent's index line must match the child's content. A broken route = following the index but "can't find the leaf"
3. **Breadth first, branch only when unique**: each layer should cover broadly — generic entries stay at the upper layer; only truly unique content, which would confuse the upper layer, opens a new branch. Before branching, ask: "Is this content unique enough? Would it sit fine one level up?" — avoid fragmentation = avoid waste

## Leaf Spec

- **Two leaf forms (no layers beneath a leaf — the leaf is the path's terminus; oversized leaves split into sibling leaves or get promoted to a sub-branch)**:
  ① **One-line entry** = small lesson / pitfall / pointer (the plan itself lives in a project folder or a skill)
  ③ **Leaf file** = full execution plan (operating SOP, usage of a specific skill) — when a plan is too big for one line, let the leaf become its own file `mem-leaf-<scene>-<leaf>.md`, and leave a "plan name + one-line essence + filename" pointer on the branch. Leaves need not be crammed into one line, and won't inflate into a second memory sea
- **Naming spec (dual prefixes)**: sub-branch file = `mem-skill-<scene>-<subtopic>.md` (routing node), leaf file = `mem-leaf-<scene>-<leaf>.md` (execution terminus) — the two node types carry different prefixes, so a filename announces its own role while you're reading the index; existing sub-branch names stay untouched (backward compatible)
- **Two-tier quality gate**: by importance, only [decided] (explicitly stated by the user; when superseded, the revision replaces it, the lesson stays in the live rule as a negative clause, and the original line is removed — bak files keep history naturally) and [verified] (executed and validated, updatable on new evidence) enter the leaves — everything else is not recorded. Unverified assumptions don't enter the tree; they get promoted after validation. The tree only carries ripe fruit
- **Failure-handling principle (user decision, 2026-12-13): failures don't enter the tree** — store only the most refined working SOP; following it succeeds 99.99% of the time (avoidance is already encoded in the steps). Don't pre-optimize: when a real problem surfaces across many repetitions, review which step failed — the conclusion is distilled on the spot into an SOP/rule revision (a negative clause or warning line in the relevant step); once revised, its job is done, and that revision IS the memory tree updating — no failure files, no failure narratives. The tree stores routes, not history (archaeology = bak files / ledger / session search). If an SOP still fails repeatedly when followed, the SOP has a gap: revise the SOP, don't open a failure file.
- **Revisions must state acceptance criteria (user decision, 2026-12-16; three-part structure 2026-12-16)**: every SOP/rule revision states three parts — **acceptance** (what counts as passing; never just "ran once, passed") / **risk** (level; low-frequency, high-cost or irreversible scenarios tag `needs_regression_check`) / **regression** (replay method + case count; "run old vs new once each" cannot catch a race that appears once in 20 runs — bullet list is fine, no YAML required). **Tags need an exit (extended 2026-12-17)**: when tagging `needs_regression_check`, also state the removal condition, and the removal condition must **match the original failure mode** (count condition + scenario condition + environment condition — if the original problem was a multi-process race, 20 consecutive single-process passes prove nothing) — check the tag each time the scene triggers, remove it once met, and leave a one-line verification record so tags don't become permanent stickers. **Weighted sampling**: when the periodic review samples one existing SOP to re-check its premises, prefer "has external dependencies / not touched for long" over pure random.
- **Freshness (revised 2026-12-16; extended 2026-12-16)**: loop-as-metabolism stays the main mechanism (use it or lose it), but an old SOP that hasn't been touched for a long time won't update itself when it's occasionally re-invoked — **light metadata lines at the top of node files** (leaves/branches; resource/rule files may skip; existing files are not back-filled — missing tags only WARN, never block):
  - `last_verified: YYYY-MM-DD | env: <environment/version>` — update after re-verification
  - `freshness_days: N` (optional) — overrides the default 90-day warn threshold; 30 for fast-moving domains, 180 for stable ones
  - `depends_on: <API/package/version>` (optional) — **reverse lookup**: when the outside world changes (API retired / regulation amended / dependency version bump), grep `depends_on` to find the affected SOPs instead of relying on memory
  - Event-triggered expiry: on external change, proactively scan files citing the affected decision or matching `depends_on`. Two paths total: time-triggered (> threshold → WARN) + event-triggered
- **Node retirement (decided 2026-12-17)**: transitional or invalidated nodes/entries are tagged `[DEPRECATED: reason -> replacement/date]` — **pure tree routing and the grep fallback skip files containing the tag by default** (old versions keep their history but leave general retrieval, preventing the AI from grabbing a stale SOP; DEPRECATED means "superseded within the stated scope", not merely "old"); weighted sampling also skips them; the checker hints "safe to prune" once a tag is over 30 days old (advisory only), history stays in version control.
- **Dependency change propagation (decided 2026-12-17; semi-automatic)**: external dependency changes → `grep depends_on` to find affected SOPs → tag affected nodes `REVIEW_REQUIRED` (suspend unconditional reliance on old verification results; re-verify before reuse) → re-verify → update `last_verified` → remove the tag. Finding the nodes isn't governance — the propagation loop is what prevents "reminded but never acted on".
- **Minimal performance baseline (decided 2026-12-17)**: `benchmarks/` maintains 15-20 real-task cases (four categories: direct routing hit / alias fallback / cross-scene guard including DEPRECATED non-hits / cold-start & dependency reverse lookup); run `python3 scripts/run_mini_bench.py --cases benchmarks/cases.yaml --tree <dir>` after any major routing/distillation/retrieval rule change — roll back on regression. Grows into the full six-category 100-case suite (A/B/C comparison + CostPerSuccess) once cases accumulate — see benchmarks/memory_tree_benchmark.md.
- **Cold-start protocol (no matching branch / leaf on the tree)**:
  ⓪ **Check your own past archives and the local tree first (proven 2026-12-14; extended 2026-12-16)**: historical session tool output and workflows are archived as plain-text JSON files (grep-able) — when the user says "remember? / you could try X", grep the archives + memory directory for old workflows before judging "new scene". **grep fallback when routing misses (2026-12-16; extended 2026-12-16)**: before declaring "the tree has nothing", run one keyword grep over the local `mem-*.md` files — **search scope = body text + header `keywords:` / `aliases:` lines** (EN/CN synonyms, colloquial phrasing — bridging the "described differently" semantic gap); a wrong root pick misses the entire subtree, and the grep fallback prevents re-treading a problem that's already documented. Hit → switch back to normal routing; still nothing → external search.
  ① Decide: "new scene" or "new leaf on an existing branch"
  ② **Search the community's solutions first** (web search + official docs + GitHub issues)
  ③ Synthesize an execution plan and execute; for a new scene also create a minimal node (iron rules + 3 lines) — never leave it blank
  ④ **Write back after execution**: merge the generic solution found + our field corrections into a leaf entry or leaf file — external knowledge is internalized only after surviving real execution. The tree grows on two engines: your own scars + community wisdom

## The Experience Feedback Loop (run it on every task)

1. **Task arrives → identify root**: what scene is this → check the scene index in MEMORY.md → read the matching node
2. **Execute → follow branch**: do it per the node's framework + mounted skills + workflow; trust the node, not impressions
3. **Done → feed back to the same route** (the critical step; skip it and memory stops growing): new lessons / decisions / pitfalls get patched back into that scene's node file. Pitfalls at the skill level go into the matching skill (source-of-truth split: workflow pitfalls → skill; scene strategy → mem node). Write feedback in the same batch as the completion report — never "next time" (you'll forget next turn)
4. **Branch matures → natural divergence**: too many entries on one branch → split into a sub-branch file (`mem-skill-<scene>-<subtopic>.md`), parent keeps a one-line pointer — that's how unlimited branching grows

## SOP-ize Everything (user decision, 2026-12-13)

- **Turn every action into a process, a norm, an SOP as far as possible** — induced from actual experience: the second time you do something, there should already be an SOP to follow; improvisation is allowed once, and once it works it settles into steps immediately
- The raw material for induction is **the actual execution record** (commands, parameters, pitfalls, verification methods) — not after-the-fact imagination; file it into the matching skill or node — an SOP without a home is a debt
- Two sides of one coin with the feedback loop: the loop **writes lessons back**, SOP-ization **promotes** them into a shape anyone can follow next time

## Three-Stage Evolution: Experience → Knowledge → Wisdom (decided 2026-12-12)

The memory tree is built on top of the language model to form the agent's brain: the model is the reasoning cortex (frozen weights), the tree is the memory layer that keeps growing, and the loop is the cognition cycle (verify → distill → retrieve). One tree, two views — the **routing view** goes coarse → fine (root = scene → branch = route → leaf = plan, above); the **evolution view** settles bottom-up, and getting smarter with use rides on this upgrade chain:

1. **Stage 1 · Experience accumulation (leaves)**: every task's [decided] + [verified] entries settle into leaves — feedback-loop step 3, the foundation
2. **Stage 2 · Knowledge tree (branches)**: when ≥ 3 verified entries accumulate in the same domain → trigger a distillation: condense individual cases into "knowledge" written into the branch layer's frameworks and methodology. Knowledge must carry an **evidence backtrace** (citing the verified entries and dates that support it); it is marked [usable] only after being applied successfully ≥ 1 time, otherwise it stays [candidate]
3. **Stage 3 · Wisdom tree (roots)**: when multiple knowledge entries converge on the same principle → condense into "wisdom" written into the root layer — cross-scene judgment criteria (when to apply, when not to, how to weigh trade-offs). Stage 3 is deferred until knowledge accumulates to a convergence point

**The lifeline = the write gate**: compounding cuts both ways — bad experience compounds too. Only [decided] + [verified] enter leaves, distillation must trace back to evidence, wisdom must be applied-and-validated. Keep garbage out, and the compounding stays clean.

### Three-layer architecture (2026-12-17 cross-review consensus — ChatGPT×Gemini mutual critique; user decision: build the architecture first, fill only real cases)

**The three layers measure content MATURITY; tree root→branch→leaf measures ORGANIZATIONAL POSITION — two dimensions, never hard-mapped** (a leaf ≠ the experience layer: storage position ≠ maturity; decided/verified are evidence tags, not tiers). The three-question triage above governs in-branch distillation; this section governs cross-layer promotion:

1. **Experience layer = `experiences/EXP-*.md` sidecar records (outside the tree; never enters routing or the grep fallback)**: record both successes and failures of valuable task runs ("failures don't enter the knowledge tree" ≠ "failures aren't recorded") — task purpose, key conditions, approach, `result: SUCCESS|FAILURE`, failure_mode (failure boundaries & pitfall conditions, not a running log), lesson, source; never bulk-copy raw inputs/outputs. Format source of truth = `templates/EXP-record.md`; checker section K validates format and references
2. **Knowledge layer = tree SOPs + the promotion evidence chain**: SOP leaf headers carry `maturity: CANDIDATE` + `experience_refs:` (pointing at EXP files) — **only ≥3 independent SUCCESS records from different tasks qualify for a promotion request, confirmed manually before flipping to `maturity: VERIFIED_SOP`** (retries of the same task don't count; failure records must never serve as success evidence, but their failure_mode should become SOP constraint clauses; hitting the threshold merely makes it eligible). Existing SOPs are not retrofitted (progressive adoption)
3. **Wisdom layer = `wisdom/WIS-*.md` standalone cross-branch index (branches never merge)**: **4-field lean card** (2026-12-17 Gemini amendment) — ① core principle & mechanism (domain-agnostic abstraction: "API rate-limit backoff" → "backoff/degrade under constrained external resources") ② applicable scenes + problem pattern (**dual-key index**: scene tag + problem_pattern tag such as retry-backoff / idempotent-dedup / boundary-guard) ③ non-applicable conditions (when it fails) ④ evidence & sources (source SOPs + transfer-test records). Format source of truth = `templates/WISDOM-card.md`
   - **Candidate pool intake**: I cross-branch similarity hints + depends_on links → human judgment of "is there a genuinely shared underlying mechanism" (similar keywords ≠ wisdom; depends_on is dependency impact analysis, not a wisdom engine) → only then create a card
   - **Promotion gates**: ≥2 valid SOPs from different scenes sharing the same underlying structure + an articulated common mechanism → `status: HYPOTHESIS`; 1 independent cross-domain success = transfer provisionally holds (TESTING); **2 independent cross-domain successes + 1 non-applicability boundary check → `status: VALIDATED`**; refuted → REJECTED
   - **W5 linkage**: when a source SOP is tagged REVIEW_REQUIRED or DEPRECATED → its wisdom card must be re-reviewed (checker WARN); higher-order principles on defunct foundations stand on sand
   - **Red lines**: Mini Benchmark simulated scores only validate system capability and **never count as real promotion evidence** — you cannot prove wisdom with exam questions you wrote yourself; cross-domain applications don't spawn separate SOPs (principles live on the card, operations return to per-domain SOPs); no complex wisdom retrieval engine (dual-key + existing tree routing + grep suffice)

## Injection Mechanics and Split Thresholds

- **MEMORY.md is injected into context every turn** — its size directly eats per-turn tokens, so it can only be an index
- Child files are not injected; **read on demand** (one-time cost)
- USER.md is injected every turn too — same rules apply
- **Every file has dual identity**: it is indexed content to its parent, and an index to its children
- **Split threshold: one file >~50 lines or ~5KB → split one level down** — branching depth is unlimited
- Child files live flat in the memory directory (avoid deep folders): scene tree = `mem-skill-<scene>.md`, sub-branch = `mem-skill-<scene>-<subtopic>.md`, deeper forks continue the segment naming
- **Resource layer (cross-scene shared)**: service credentials / engine settings / GUI operations — not scenes; data shared across scenes, named `mem-<topic>.md`

## Per-File Structure (three sections) + Rule Layering (user decision, 2026-12-15)

**Mount each rule at the highest scope where it applies — this keeps the root lean and guarantees path completeness:**

1. **Iron rules / rule section** (1-3 lines, be frugal): highest-priority never-violate rules + high-risk irreversible operations (deletion, payments, send-type actions).
   - Root = **cross-scene rules** (auto-injected every turn; only rules that apply to every scene)
   - Branch = **scene rules** (always read when the scene is opened; only rules that apply to the whole scene)
   - Leaf = **leaf-level rules** (always read at execution; only rules specific to this leaf)
   - Wrong layer = architecture bug: a global rule in a branch → promote to root; a single-scene rule in the root → demote to a branch; a scene-wide rule in a leaf → promote to the branch
2. **Index section** (if split): one line per child file, "`filename` | one-sentence description"; **use a `filename.md` pointer only for files that exist** — planned splits are written as "reserved name X, not created" without a .md suffix
3. **Content section**: topic entries, one per line, each carrying a source-of-truth pointer (skill file / README / config path); leaf entry format = **cue (when it triggers) / lesson (the rule) / source pointer** (required) + evidence / confidence (optional, strengthened in the evolution phase)

**Path-completeness invariant**: arriving at any leaf, the rules in hand = root (always present) + branch (read while routing) + leaf (read at execution) = everything needed to execute that leaf — no duplication, no gaps. Rule files (e.g., a channel persona) are indexed under the root's "rule files" section and loaded when the scene needs them.

**Pure-routing-node clause (root-cause fix for the 2026-12-15 cross-validation misjudgments)**: a parent whose content is fully delegated to children may omit the content section — iron rules + index alone are compliant; the index section is required only for files that have child files. **Quote this spec verbatim in audit/ledger prompts** — a reviewer judging the spec from memory will misjudge (measured: a cross-validator flagged 6 files "missing index/content sections", all invalid). Resource-layer sub-files are named `mem-<topic>-<subtopic>.md` and exempted by the validator alongside their parent.

**Tool-enforced validation**: after any change run `python3 scripts/check_memory_tree.py [dir]` (broken links / orphans / structure / naming / thresholds / cross-file duplicates; exit 1 blocks delivery). **Health monitoring (2026-12-16, advisory only)**: G staleness warning (`last_verified` older than its `freshness_days` (default 90) → WARN stale node — stale = awaiting re-verification, not confirmed invalid; confirmed invalid = superseded by a revision) and I cross-branch similarity hint (high keyword overlap → HINT + triage question: **"same method/template (extract a shared skill)? or just talking about the same thing (keep separate contexts, don't merge)?"**). **I triage records (extended 2026-12-17)**: after judging a pair, tag either file `[I-REVIEWED]` (plus `[EXTRACTED]` extracted / `[REJECTED]` not-mergeable), **binding node versions**: `[I-REVIEWED] nodes: <file>@<last_verified-date>, <file>@<date> reason: ...` — once either node is re-verified and versions no longer match, the checker re-raises the hint (preventing an old verdict from permanently suppressing a new signal); the checker skips reviewed pairs whose versions still match, so the same hint doesn't spam; I is always a candidate-discovery mechanism, never auto-merge.

**Evolution deferred (user decision, 2026-12-15)**: A/B contrast probing (borrowed from Harness²' Propose–Probe–Compose) and mandatory evidence/confidence fields — revisit after normalization is solid.

## Write-Decision Tree (where new memory goes)

1. Is it an iron rule (highest-priority constraint + high-risk irreversible operation)? → the iron-rules zone of MEMORY.md itself (spends index budget — be frugal)
2. Is it a scene's framework / workflow / pitfall? → into the matching scene node; no node → create `mem-skill-<scene>.md` + add one index line; **plan too big for one line → create `mem-leaf-<scene>-<leaf>.md`, leave a pointer on the branch**
3. Cross-scene shared data? → into a resource-layer file
4. Fine-grained pitfalls (commands / params / flows)? → first ask "is there a matching skill" — content covered by a skill lives in the skill as source of truth; memory keeps only a one-line pointer
5. One-off details, incident history? → **don't record**
- File over threshold → split first, then write

## Example Layout

```
memories/
├── MEMORY.md                    # root index: iron rules + scene index + resource index
├── mem-skill-analysis.md        # branch: analysis (verification framework / scenario planning)
├── mem-skill-coding.md          # branch: coding (TDD pipeline / debugging)
├── mem-skill-secretary.md       # branch: secretary tasks (triage / scheduling / weekly review)
├── mem-skill-video.md           # branch: video production (pipeline source + QC rules)
├── mem-skill-coding-game.md     # sub-branch: coding → game (split when over threshold)
├── mem-services.md              # resource: services / credential locations
├── mem-engines.md               # resource: local engines
└── mem-vision.md                # resource: vision / GUI
```

## Periodic Review (pairs with the user's "full review" command)

1. Measure every file's line count: split those over threshold
2. Sweep duplicates: an entry in both memory and a skill → change the memory side to a pointer; **do not merge across branches** — each branch keeps its own contextual version (the same lesson reads differently in different branch contexts); only "memory vs skill source-of-truth" duplicates are handled
3. Sweep stale values: numeric decisions (counts / paths / versions) updated one by one
4. Sweep dead content: for a superseded decision, once the lesson is distilled into the live rule (negative clause), remove the original line — bak files keep history naturally; failures don't enter the tree (see Leaf Spec · Failure-handling principle)
5. **Two-way reconciliation**: ① index→file: every file an index line points to exists ② file→index: every mem-*.md in the directory is referenced by some index line. Orphan files and dangling pointers are handled in the same pass: keep → add to the index; retired → delete after distilling the lesson into the live rule. One-line **bash** (don't port to sh — process substitution is a syntax error in dash/sh, but that's a loud failure caught on the spot, not worth POSIX-ifying): `comm -3 <(ls *.md | sort) <(grep -o '[a-zA-Z0-9_-]*\.md' MEMORY.md | sort -u)` (read the diff with judgment: root files MEMORY.md/USER.md not being in the index is normal; template lines containing `<>` produce a false orphan `.md`, ignore)
6. **Refinement / distillation (auto, no asking — user decision, 2026-12-15)**: when a branch accumulates more than 3 leaves, distill automatically and mention it once at the end of the report. **Distillation trade-off principle (user decision, 2026-12-16)**:
   - **Discard**: every run's "input variables" (questions / research content / case details) and "outputs" (stored files, numbers, process narratives) — those are per-run data, not skill
   - **Keep & upgrade**: stable, input-agnostic "process and architecture" → restructure into a formal SOP (two sections: process / invariants, placed in the skill as source of truth; the skill never accumulates case noise)
   - **Post-distillation record**: the leaf keeps only a one-line scorecard (N runs, N clean, convergence state, SOP source pointer) — **never record each run's inputs or outputs**
   - Every subsequent run just follows the SOP; run content never piles into skills or leaves again
   - **Examples (de-identified)**: ① a consultation tool skill with four battle records → restructure into a two-section SOP (process / invariants), leaf keeps one line "4/4 clean, converged, SOP = this skill"; ② a browser-automation branch with per-battle records → invariants promoted to branch knowledge (input / submit / completion criteria), per-run URLs, coordinates and screenshots deleted; ③ a content-production branch with per-episode lessons → repeated QC iron rules promoted to the branch, leaves keep only episode-specific deltas and todos

## Retrieval = Pure Tree Routing + grep Fallback (revised 2026-12-16)

The main path is unchanged: identify root → follow branch → pick leaf, single channel — no cross-linking, no vectors. **The one exception = fallback when routing misses (2026-12-16)**: before the cold-start protocol declares "the tree has nothing", run one keyword grep over the local tree (see cold-start protocol step ⓪) — **search scope = body text + header `keywords`/`aliases` lines** (bridging synonym and colloquial gaps without vectors); a wrong root pick would miss the entire subtree. Hit → switch back to normal routing; still nothing → go search externally.

## Operational Pitfalls

**Platform-specific pitfalls moved to `references/ops-pitfalls.md` (load only before executing memory-write operations, saving tokens every turn); elsewhere, swap in your own platform's pitfalls. The principles are universal: read before write, verify zero loss after migration, patch glues lines at file end.**
