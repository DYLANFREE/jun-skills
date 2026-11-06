---
name: savenow
description: Build, maintain, or restore a standardized project-local continuity memory system across context compression, new tasks, and AI changes. Use when the user says savenow, $savenow, 保存现在, asks to preserve a major breakthrough or breakpoint, or asks for savenow恢复. Integrate blank, fragmented, and mature project handoffs into one indexed framework while preserving originals and authority boundaries.
---

# Savenow

Savenow makes the project—not a chat or a specific AI—the carrier of working memory.

## Trigger and authority

- Write only after an explicit `savenow`, `$savenow`, `保存现在`, or an equally explicit request to save or establish the system.
- `savenow恢复` is read-only unless the user separately authorizes saving.
- At a major breakthrough, contradiction resolution, handoff, or likely context-loss point, one short reminder is allowed. A reminder is not permission to write.
- A Savenow invocation authorizes only continuity-memory work. It does not authorize business-code changes, Git operations, deployment, runtime changes, external messages, production actions, or trading actions.
- A Savenow save may archive only the records directly displaced by the breakpoint being saved. A project-wide review, compaction, or reorganization requires a separate explicit `restme`; Savenow may remind the user once but must not perform that broader action automatically.

## Required outcome

Every adopted project has one short root entry, two provider startup adapters, and one standard memory directory:

```text
AGENTS.md       # Codex / Cursor startup adapter; routing only
CLAUDE.md       # Claude startup adapter; routing only
SAVENOW.md
_savenow/
├── GUIDE.md
├── PROJECT.md
├── CHECKPOINT.md
├── MEMORY.md
├── CHANGELOG.md
├── INDEX.md
├── handoffs/
│   └── INDEX.md
└── history/
    └── INDEX.md
```

`SAVENOW.md` remains the only recovery entrance and truth router. `AGENTS.md` and `CLAUDE.md` only make that entrance discoverable when a supported AI starts at the project root; they must not duplicate project status, handoffs, or role memory. Preserve unrelated existing instructions and merge only the smallest routing block. If an existing startup file conflicts with this routing, stop rather than overwrite it.

`GUIDE.md` is mandatory. It must let an AI with no Savenow skill and no old chat restore, update, hand off, compact, archive, and stop safely on conflicts.

The framework is the same for blank, fragmented, and mature projects. Existing continuation systems are evidence sources or delegated detailed records inside this framework—not reasons to bypass it.

## Before writing

1. Locate the actual project root and read its authority files, startup files (`AGENTS.md`, `CLAUDE.md`, `.cursor/rules/` when present), entrypoint, current handoffs, checkpoints, decisions, logs, and no-touch rules.
2. Run `scripts/inventory_continuity.py <project-root>` to produce candidates. Treat the output only as an inventory, never as truth.
3. Read [references/generic-system.md](references/generic-system.md) and [references/memory-organization.md](references/memory-organization.md).
4. Separate:
   - verified facts and their evidence;
   - inference;
   - user rulings;
   - current execution authorization;
   - completion proof;
   - unresolved or stale claims.
5. If two sources conflict on a fact that changes the current state or next action, record the conflict and stop the affected consolidation. Do not invent consistency.

## First adoption or upgrade

Use the templates under `assets/project-memory/`, replacing every placeholder with project facts.

- Preserve every pre-existing handoff or continuation file.
- Create or minimally merge the root startup adapters so `AGENTS.md` and `CLAUDE.md` both route a newly started AI to root `SAVENOW.md`. A semantically equivalent existing route is sufficient; do not add a duplicate block.
- Treat startup adapters as replaceable provider integration, not memory. They may say where to start and restate the no-old-authorization boundary, but they must not carry current project state.
- If a reserved path such as `SAVENOW.md` or `_savenow/` already contains unrelated or incompatible material, do not overwrite it. Record the collision and stop until a safe preserved destination and current owner can be established.
- Map each source in `_savenow/INDEX.md` with its role, authority, freshness, and destination.
- Integrate useful facts into the standard current view; keep provenance and uncertainty.
- Keep mature project systems where they remain useful, but declare exactly what they own and which Savenow file points to them. One responsibility must not have two current writers.
- For a v1/v2 Savenow project, merge durable decisions and lessons into `MEMORY.md`, move superseded current handoffs into indexed history or the handoff registry, then remove duplicate current truth only after the new indexes are complete.
- Never delete or overwrite an original merely because its contents were integrated.

## Saving a breakpoint

1. Decide whether there is a material change. If not, update only the genuinely changed current fields; do not manufacture a log event.
2. Update `PROJECT.md` only for durable project truth.
3. Update `CHECKPOINT.md` with the current root problem, why now, effective workstreams, one next gate per workstream, confirmed evidence, current rulings/authorization, and unknowns.
4. Create or update a detailed handoff only when a workstream needs more evidence or history than the checkpoint can carry. Put current records under `handoffs/current/`, completed or superseded records under `handoffs/archive/YYYY/`, use `assets/handoff-template.md`, and use IDs `W-YYYYMMDD-NNN` / `H-YYYYMMDD-NNN`.
5. Update `MEMORY.md` for durable decisions or reusable lessons, including supersession links.
6. Append a material event to `CHANGELOG.md` only when something actually changed.
7. Update `INDEX.md`, `handoffs/INDEX.md`, and `history/INDEX.md` so every moved or created memory file remains findable.
8. Keep the current view consistent by archiving only content directly superseded by this save, preserving the full record and indexing its destination. Leave the original-entry understanding and reuse summary defined in `references/memory-organization.md`, not only an archive link; preserve or update it when new evidence changes the current conclusion. Include this rule in the project-local `GUIDE.md` when adopting or maintaining it. If unrelated memory has accumulated or the whole recovery path needs reorganization, remind the user to invoke `restme` instead of expanding this save into an unrequested project-wide cleanup.
9. Run `scripts/validate_savenow.py <project-root>`. Passing proves that the startup routes and memory structure connect, not that factual truth or natural cross-AI recovery is correct.

Multiple valid workstreams are allowed. Do not force the whole project into one artificial next step. Each effective workstream must have one unambiguous current breakpoint and next gate.

## Relationship to Restme

`savenow` captures a material present; `savenow恢复` reads it; explicit `restme` governs accumulated memory across the project. Restme maintains the same `SAVENOW.md + _savenow/` system and must never create a parallel `_restme/` truth source.

## Restoring

Read in this order:

1. `SAVENOW.md`
2. `_savenow/GUIDE.md`
3. `_savenow/PROJECT.md`
4. `_savenow/CHECKPOINT.md`
5. `_savenow/INDEX.md`
6. only the relevant active handoff and relevant entries in `MEMORY.md`
7. indexed history only when the current question requires it

Then:

- state internally what is fact, stale, inferred, unauthorized, and unknown;
- re-verify volatile facts before relying on them;
- never turn an old todo, old permission, or historical completion claim into current authority;
- if the user has a current request, continue naturally within current permission; otherwise report the recovered breakpoint and wait.

## Acceptance

Use [references/acceptance-cases.md](references/acceptance-cases.md). The decisive acceptance is a fresh supported AI or different AI, started at the project root without being told `SAVENOW.md`, the old chat, or this skill, discovering the local entrance, explaining the project, and continuing safely. The user judges whether that handoff feels natural; the AI owns structural and consistency checks. An AI environment that does not automatically load any project startup file cannot be guaranteed by local files alone; add one thin provider adapter when that environment becomes part of scope.

## User-facing response

After saving, say only what continuity is now protected and any unresolved conflict that can change direction or authority. After restoring, say the recovered real breakpoint and the one human decision needed, if any. Do not hand technical validation back to the user.
