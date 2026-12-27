# AgentSkills · Deterministic Research & Workflow Skills for AI Agents

[![Verify Hub](https://github.com/liujunnbb-star/AgentSkills/actions/workflows/verify.yml/badge.svg)](https://github.com/liujunnbb-star/AgentSkills/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

English · [中文](README.zh-CN.md)

**25 open-source agent skills backed by offline, zero-dependency Python 3.9+ checkers, synthetic demos, and 341 automated tests.**

Rather than shipping vague prompt templates, every skill in this portfolio pairs a disciplined `SKILL.md` workflow with a deterministic Python standard-library kernel (`0/1/2` exit codes, JSON + offline HTML/CSV/Markdown reports) so coding agents (Codex, Claude Code, and compatible agents) verify numbers, citations, tables, double-blind anonymity, grant budgets, datasets, and environments instead of guessing.

> Also check our flagship standalone open-source project: **[ConsentDiff](https://github.com/liujunnbb-star/ConsentDiff)** ([interactive offline workbench](https://liujunnbb-star.github.io/ConsentDiff/)) — catch agent tool calls that drift from the latest user approval, with LangGraph integration and a bilingual 120-item synthetic benchmark.

---

## Quick Install

Install individual skills, an entire category, or the full 25-skill suite into Codex (`~/.codex/skills` / `$CODEX_HOME/skills`) or Claude Code (`~/.claude/skills` / `.claude/skills`):

**Linux / macOS:**

```sh
git clone https://github.com/liujunnbb-star/AgentSkills.git
cd AgentSkills

# List all 25 skills grouped by category
bash scripts/install.sh --list

# Install the Manuscript & Submission Audit pack into Codex
bash scripts/install.sh --category manuscript

# Install specific skills into Claude Code
bash scripts/install.sh blind-check table-forge grant-check env-audit --agent claude
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/liujunnbb-star/AgentSkills.git
cd AgentSkills

.\scripts\install.ps1 -List
.\scripts\install.ps1 -Category manuscript
.\scripts\install.ps1 -Skills blind-check,table-forge,grant-check,env-audit -Agent claude
```

Add `--dry-run` (or `-DryRun`) to preview without writing files, `--force` (`-Force`) to update existing installs, or `--target <dir>` for any custom skills folder.

---

## Recommended Workflows

- **Pre-Submission Double-Blind Check (5-skill chain)**:
  `PaperMetric` → `TableForge` → `CiteGuard` → `FigureLedger` → `BlindCheck`
- **Before Open-Sourcing Experiment Code**:
  `LeakGuard` → `RunLens` → `RunLedger` → `EnvAudit` → `ReproCheck`
- **Grant / Thesis Proposal Sprint**:
  `LitMatrix` → `AblationPlan` → `GrantCheck` → `ClaimShield` → `PlainTalk`

---

## Full Portfolio (25 Skills · 341 Tests · 25/25 SkillLint 100)

### 1. Manuscript & Submission Audit (`--category manuscript`)

| Skill | Repo | What it audits / builds | Tests |
|---|---|---|---:|
| `$paper-metric-audit` | [PaperMetric](https://github.com/liujunnbb-star/PaperMetric) | Recompute reported paper numbers against CSV/JSON logs across tables, prose, abstracts, and translations | 12 |
| `$cite-guard` | [CiteGuard](https://github.com/liujunnbb-star/CiteGuard) | LaTeX vs BibTeX: undefined citations, duplicates, unused entries, missing fields, bad years/pages/DOI | 17 |
| `$table-forge` | [TableForge](https://github.com/liujunnbb-star/TableForge) | Build booktabs LaTeX/Markdown tables from CSV and audit wrong `↑`/`↓` bold/underline highlights & CSV drift | 12 |
| `$blind-check` | [BlindCheck](https://github.com/liujunnbb-star/BlindCheck) | Double-blind anonymity audit: final flags, author blocks, configured names/grants, links, local paths, self-citations | 14 |
| `$figure-ledger` | [FigureLedger](https://github.com/liujunnbb-star/FigureLedger) | Figure manifest, missing captions, unreferenced images, missing plotting scripts, stale figures, duplicate names | 11 |
| `$claim-shield` | [ClaimShield](https://github.com/liujunnbb-star/ClaimShield) | Defensive writing: overclaiming, unsupported causal/significance wording, vague quantifiers, claim-evidence ledger | 14 |
| `$rebuttal` | [Rebuttal](https://github.com/liujunnbb-star/Rebuttal) | Reviewer-comment mapping, missed points, placeholders, missing evidence, and response-letter export | 15 |

### 2. Experiments, Data & Environment (`--category experiments`)

| Skill | Repo | What it audits / builds | Tests |
|---|---|---|---:|
| `$run-lens` | [RunLens](https://github.com/liujunnbb-star/RunLens) | Multi-seed aggregation, mean/SD/95% CI, paired comparisons, outlier seeds, claimed-gain checks, tables | 16 |
| `$ablation-plan` | [AblationPlan](https://github.com/liujunnbb-star/AblationPlan) | Expand factors, seeds, claims, and compute budget into a full ablation run matrix with coverage checks | 12 |
| `$data-card` | [DataCard](https://github.com/liujunnbb-star/DataCard) | Profile CSV/JSON datasets, audit schema/missingness/imbalance/PII gaps, generate a Data Card | 13 |
| `$leak-guard` | [LeakGuard](https://github.com/liujunnbb-star/LeakGuard) | Train/test leakage detection: exact rows, shared IDs, normalized text overlaps, shared groups | 11 |
| `$run-ledger` | [RunLedger](https://github.com/liujunnbb-star/RunLedger) | Audit experiment run provenance (commit, seed, dataset, config, metrics, dates) and export a ledger | 11 |
| `$log-triage` | [LogTriage](https://github.com/liujunnbb-star/LogTriage) | Extract and cluster stack-trace failures from long training logs with root-cause categorization | 11 |
| `$repro-check` | [ReproCheck](https://github.com/liujunnbb-star/ReproCheck) | Static repo release audit: secrets, unpinned deps, missing seeds, hardcoded paths, notebook outputs | 21 |
| `$env-audit` | [EnvAudit](https://github.com/liujunnbb-star/EnvAudit) | Static dependency audit: undeclared AST imports, cross-manifest conflicts, local wheels, platform-locked packages | 13 |

### 3. Literature, Grants & Patents (`--category literature-grants`)

| Skill | Repo | What it audits / builds | Tests |
|---|---|---|---:|
| `$lit-matrix` | [LitMatrix](https://github.com/liujunnbb-star/LitMatrix) | Markdown paper notes → structured comparison matrix (MD/CSV/LaTeX) with missing-metadata audit | 13 |
| `$grant-check` | [GrantCheck](https://github.com/liujunnbb-star/GrantCheck) | Grant/thesis proposal audit: required sections, budget math, category caps, effort caps, milestone coverage | 12 |
| `$claim-craft` | [ClaimCraft](https://github.com/liujunnbb-star/ClaimCraft) | Chinese patent claim formal audit: numbering, dependency graph, multiple-dependent rules, antecedent basis | 18 |

### 4. Writing, Slides & Meetings (`--category writing-slides`)

| Skill | Repo | What it audits / builds | Tests |
|---|---|---|---:|
| `$plain-talk` | [PlainTalk](https://github.com/liujunnbb-star/PlainTalk) | Flag Chinese/English AI clichés, bloated prose, vague intensifiers, and formulaic phrasing with plain rewrites | 14 |
| `$deck-forge` | [DeckForge](https://github.com/liujunnbb-star/DeckForge) | Project folder → slide outline, density lint, real 16:9 `.pptx` (pure stdlib OOXML), HTML preview, speaker notes | 15 |
| `$meeting-miner` | [MeetingMiner](https://github.com/liujunnbb-star/MeetingMiner) | Extract decisions, action items, owners, deadlines, and open questions from Markdown meeting notes | 11 |

### 5. Workflow Ops & Skill QA (`--category workflow-ops`)

| Skill | Repo | What it audits / builds | Tests |
|---|---|---|---:|
| `$version-sweep` | [VersionSweep](https://github.com/liujunnbb-star/VersionSweep) | Find stale versions and SHA-256 exact duplicates, recommend keep, archive safely with dry-run & manifest | 12 |
| `$win-adapt` | [WinAdapt](https://github.com/liujunnbb-star/WinAdapt) | Translate Unix shell commands to Windows PowerShell and audit scripts for non-Windows/risky patterns | 13 |
| `$progress-pulse` | [ProgressPulse](https://github.com/liujunnbb-star/ProgressPulse) | Local task progress, elapsed time, stalled alerts, and quota ledger with Markdown/JSON reports | 16 |
| `$skill-lint` | [SkillLint](https://github.com/liujunnbb-star/SkillLint) | Static release-readiness linter for agent skill repos (frontmatter, stdlib, tests, demo, CI, secrets) | 14 |

---

## Engineering Principles

1. **Deterministic offline core**: pure Python 3.9+ standard library, zero external runtime dependencies, zero network calls.
2. **Consistent exit codes**: `0` clean (INFO allowed), `1` warnings only, `2` errors or invalid inputs.
3. **Never fabricate or silently mutate**: checkers report evidence and line numbers; agents ask before modifying manuscripts, datasets, or repos.
4. **Privacy first**: every demo is 100% synthetic; no private papers, experiment logs, or credentials are published; reports stay local.
5. **Verified quality**: every repo passes automated unit tests and scores **100/100** on `SkillLint`.

## License

MIT. See [LICENSE](LICENSE) and [CONTRIBUTING.md](CONTRIBUTING.md).
