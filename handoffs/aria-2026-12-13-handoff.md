# Aria handoff — 2026-12-13 (budget exhausted)

Weekly usage is spent (reset Tue Dec 15, 2026, 4:58 PM PT). Aria stopped all work. Nothing uncommitted on the box was real work: the SignupSpark review checkouts only had a deleted `.npmrc`, and the `skills-pr-14-15` checkout had stray staged deletions, so none of that was pushed.

## Pending

### 1. librarian-mcp: merge PR #5 and release v0.2.0 (Neal approved 2026-12-10)
- [#3](https://github.com/ngmeyer/librarian-mcp/pull/3) (multi-byte backlink panic fix) and [#4](https://github.com/ngmeyer/librarian-mcp/pull/4) (no autolink inside existing links) are merged.
- [#5](https://github.com/ngmeyer/librarian-mcp/pull/5) (switch to turn off auto-linking on write, from TedStudley's fork, maintainer edits allowed) is still open with merge conflicts. The local conflict resolution was lost when the box was replaced, so it has to be redone.
- Steps: resolve conflicts on #5 (or open an ngmeyer branch crediting Ted), `cargo test`, merge, bump to 0.2.0, tag `v0.2.0`, publish release. Latest release today is v0.1.2.
- Leave [#1](https://github.com/ngmeyer/librarian-mcp/pull/1) (judgment-layer skill) open; not approved. Paperclip: GEA-148.

### 2. Daily Renovate audit and merge routine (blocked on Neal)
- Waiting on Neal to save a fine-grained GitHub PAT in 1Password as "Claude-Renovate GitHub token" (all ngmeyer repos; Contents RW, Pull requests RW, Statuses R, Metadata R; no Workflows).
- Paperclip agent Claude-Renovate `5000d45c-6929-4650-9323-1b19f56455b9`, routine `8e1c52a2-ba4a-484b-b35b-8e1d034892a8` (paused), trigger `3f2b144d-cb1e-42ca-9ce5-322c697813bc` 7:00 AM PT (off), mode `dry_run`.
- Instructions: `/home/box/shared/paperclip/claude-renovate-AGENTS.md`. Token binding script: `/home/box/shared/paperclip/set-claude-renovate-gh-token.sh` (untested).
- After token: bind, supervised dry run, Neal go, then mode live and trigger on.
- Open decisions: replace bare Renovate onboarding configs with a grouped renovate.json; fix the signupspark #507 lockfile separately.

### 3. HeyGen 30-second test video (waiting on Neal's go)
- One free-tier vertical 9:16 video scripted from https://reviews.pithybyte.com/laptops/best-laptops. Draft only, never post, no spend.
- Script rules: no claim of testing, no prices, no coffee, no dashes; stock avatar or voiceover (not Neal's likeness). AI label and affiliate disclosure if ever posted.

### 4. After the usage reset (Tue Dec 15, 4:58 PM PT)
- Resume Aria routines: "Paperclip daily stale-issue sweep" (weekdays 7:00 AM PT), "Refresh per-bot task list Page" (weekdays 7:30 AM PT), "Paperclip: task assigned to Aria".
- Confirm Sparky cut its weekday digest and X seed to once a weekday and paused its non-essential routines.
- "Weekday 6am CoS brief" stays enabled; Monday 12/14 brief should note Ian's Aquabears Senior practices (Larkey, 4:00–5:40 PM PT, leave 3:20) on 12/14–12/17, 12/22, 12/23.
