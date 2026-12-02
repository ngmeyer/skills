# Handoff: review of five third-party skills (as of Dec 2, 2026)

Neal sent a reel on Nov 29 with five skills and asked: "More skills to evaluate and install if viable". This is the outcome. Nothing third-party was installed or vendored into this repo.

## Verdicts

| Skill | Repo | Verdict | Why |
|-------|------|---------|-----|
| security-audit | cloudflare/security-audit-skill (MIT) | **Keep, install** | Strongest of the five. One skill: markdown plus two zero-dependency Node validators (fs/path only, no network). Guidance mode by default; the full six-phase audit runs only on an explicit ask, with budget control. Overlaps his rigorous-review and adversarial-review --security. |
| marketingskills | coreyhaines31/marketingskills (MIT) | **Keep a 14-skill subset** | 53 skills, high quality, active. No hooks, injection or telemetry. Install only these skill folders: product-marketing, copywriting, copy-editing, cro, seo-audit, ai-seo, schema, emails, ads, ad-creative, launch, pricing, signup, onboarding. Skip `tools/` (CLIs that read ~100 vendor API keys; one teardown script calls a third-party API) and the full plugin. Disclosed paid partner placements. Overlap: write-well vs copywriting and copy-editing. |
| founder-skill | Jakeschincariol/founder-skill (MIT) | **Trial as a plugin** | 11 skills, four stdlib-only Python helpers, local file I/O, no network. Geared to local or physical businesses (per-unit CFO math, no MRR or churn). The consumer panel can spawn up to 100 subagents. Its board overlaps his council-review. |
| hallmark | Nutlope/hallmark (MIT) | **Ideas only** | High-quality anti-slop design pipeline, but heavy (about 25 to 30k tokens a build) with a broad trigger on any new page; optional image generation, photo downloads and a settings.json hook. Its ideas went into ux-review 1.2 (PR #13, merged): imagery rules I01 to I10 and slop tells T24 to T28. |
| rea | morluto/rea (MIT) | **Skip** | Global npm toolchain (MCP server and CLI) that writes `mcpServers` to `~/.claude.json`, unpinned npm fetches, decompilers and debuggers. Specialist reverse engineering with terms-of-service and DMCA risk. |

## Where keepers live

This repo is public and listed on skills.sh as "eleven skills I use", so vendoring third-party skills here would change its pitch. Keepers install at user level, not into this repo.

## Still on Neal

- **security-audit in claude.ai:** a packaged zip (`security-audit.zip`, built from Cloudflare's repo at commit c1c8a8c) is in the aria channel's shared files in Claude Duet. Neal uploads it in Settings > Capabilities > Skills.
- **security-audit in Claude Code:** `npx skills add https://github.com/cloudflare/security-audit-skill --skill security-audit --global` on his machine.
- **marketingskills subset and founder-skill trial:** not installed yet; install at user level when he wants them.
