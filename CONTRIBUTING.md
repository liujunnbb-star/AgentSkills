# Contributing to AgentSkills

Contributions, bug reports, and new deterministic skill ideas are welcome!

## Quality Bar for Every Skill

1. **Deterministic offline core**: Python 3.9+ standard library only, no network access, never executes target repository code.
2. **Consistent exit codes**: `0` clean (INFO allowed), `1` warnings only, `2` errors or invalid inputs.
3. **Structured reports**: output machine-readable `report.json` and self-contained escaped `report.html` (plus CSV/Markdown/TeX artifacts where helpful).
4. **Synthetic demo + automated tests**: ship a synthetic `demo/` with deliberate defects, commit `demo/preview/`, and cover normal + edge cases with `unittest`.
5. **Pass SkillLint 100/100**: run `SkillLint` against your skill repo before opening a PR.
6. **Privacy hygiene**: never commit unpublished papers, private experiment logs, real credentials, or personal machine paths.

## Adding or Updating a Skill in the Catalog

1. Update `catalog.json` with `repo`, `skill_name`, `category`, `tests`, bilingual summaries/prompts, `url`, and `topics`.
2. Update `README.md` and `README.zh-CN.md`.
3. Run `python -m unittest discover -s tests -v` to verify catalog schema and installer behavior.
