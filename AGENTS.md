# AGENTS.md — yoker-plugin-demo

## Positioning

This repository is the **reference plugin skeleton** for the Yoker
ecosystem: a minimal, complete demonstration of how to build a Yoker
plugin — tools (one with a `ToolContext`-typed config), skills, agent
definitions, a typed tool configuration class (`config_class`), and
pipeline hook factories (stored/ephemeral contributions + opt-out).

It is **documentation-as-code and a starter template**, NOT a test
fixture: no consumer repo tests against this package (DEC-23 ruling —
framework machinery is tested with synthetic fixtures in yoker-core and
yoker-cli).

## Standards

- Conform to `STANDARDS.md` (verbatim copy of the ecosystem master).
- Runtime dependency: `yoker-core>=0.15,<0.16` (floor pin, lock-step with
  the ecosystem releases). Dev: local editable link to `../yoker-core`
  (DEV-ONLY, stripped on publish).
- The manifest, README, and code must stay mutually consistent — this
  package *teaches* the plugin surface, so doc-rot here is API-rot.

## Testing policy

`tests/test_skeleton_smoke.py` is deliberately minimal — a CI smoke
wrapper, one job: "does the skeleton still yoke against the current
yoker-core floor?" It loads the package through the real `load_plugin`
and asserts manifest shape + tool/skill/agent presence. No behavioral
suite lives here.

## Management

- Git: `christophevg/yoker-plugin-demo`.
- Publishing is owner-gated (standard wave policy).
