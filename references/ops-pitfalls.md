# Operational Pitfalls — load BEFORE executing memory-write operations

Load this file only when you're about to write/migrate/split memory files — that keeps the main SKILL.md light every turn. Elsewhere: swap in your own platform's pitfalls; the principles are universal.

## Universal principles
- **Read before write** — never patch an anchor from memory; always view the actual text first (an anchor written from recollection almost always fails to match)
- **Verify zero loss after migration** — copy section by section; after the move, grep the old file for zero residue and the new file for completeness

## Example: Hermes-agent environment (swap for yours)
- Appending with `patch` glues lines at the file end — verify line count after every append
- `write_file` refuses to overwrite existing files — `read_file` first, then patch/write
- Skill management: patch the actual wording from `skill_view`, never from memory
- Skill frontmatter must include `description` (the whole operation is rejected without it)
- A skill's `delete` must be the sole operation in a call (cannot batch with `create`) — rename = create new first, delete old in the next call
- Batch skill calls are atomic: one failed op rolls back the whole batch — run fragile ops in separate batches
- The iron-rules section of MEMORY.md is never removed (highest-priority items)
- BSD `sed` with multi-line quotes breaks easily — prefer `patch` over sed/awk
