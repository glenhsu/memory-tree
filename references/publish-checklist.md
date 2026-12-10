# Publish Checklist — turn a working skill into a public repo (load only when publishing)

- ① README in English as the main body + a language-switch line at the top; add `README.zh-TW.md` (Traditional) and `README.zh-CN.md` (Simplified) — all three cross-link each other (current language bold, others clickable, never self-link)
- ② No keyword-stuffing section (reads as spam, hurts credibility) — discoverability comes from the About description + topics (GitHub searches names/descriptions/topics by default; README body needs `in:readme`)
- ③ `gh repo edit --add-topic` to fill in topic tags (discoverability = topics + README body, two layers)
- ④ Ship an English version of the skill file (`SKILL.en.md`)
- ⑤ `templates/` for adopters to copy directly + LICENSE
- ⑥ If git author is unset, set repo-level `git config user.name/email`, then `commit --amend --reset-author`
- ⑦ After pushing, sync the repo back to the local skill dir (`~/.hermes/skills/<name>/`) — the runtime loads the LOCAL copy, so a GitHub-only update never takes effect (found live 2026-12-11: local was one commit behind). Verify with `diff -rq <local> <clone> --exclude=.git`
- push fails with "could not read Username ... Device not configured" = git lacks credentials: if `gh` is installed, `gh auth setup-git` fixes it once; if `gh` is NOT installed (e.g. the WSL box, verified 2026-12-11), use the token inject-and-clean flow instead — set remote URL with token → push → immediately restore clean URL (token via github-auth skill's `gh-env.sh`, documented in mem-env.md 「GitHub 驗證」)
