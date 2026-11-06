# Universal continuity contract

## The problem being solved

Project continuity fails when current truth exists only in a chat, when several handoff files disagree, or when a mature project has useful records but no universal recovery entrance. Savenow transfers working memory into a project-local system that is readable without a specific provider, thread, or installed skill.

## Fixed framework

| File | Owns | Must not become |
|---|---|---|
| `AGENTS.md` / `CLAUDE.md` | provider startup discovery that routes to root `SAVENOW.md` | project status or a second truth source |
| `SAVENOW.md` | short recovery entrance and reading order | a second handoff |
| `GUIDE.md` | how any AI uses and maintains this system | project status |
| `PROJECT.md` | durable identity, goal, architecture, boundaries, sources of truth | daily log |
| `CHECKPOINT.md` | current project view and effective workstreams | full history |
| `MEMORY.md` | durable decisions and reusable lessons | unverified ideas |
| `CHANGELOG.md` | recent material events | activity diary |
| `INDEX.md` | file map, source authority, keyword routing, legacy integration | duplicated content |
| `handoffs/` | detailed active, parked, and historical task handoffs | an unindexed dump |
| `history/` | compacted or superseded full records | hidden current truth |

## First adoption

1. Inventory continuity candidates and identify the real authority documents.
2. Establish the standard files without replacing originals. Create or minimally merge `AGENTS.md` and `CLAUDE.md` so supported AIs discover root `SAVENOW.md`; preserve all unrelated startup instructions. A pre-existing unrelated reserved path is a conflict, not permission to overwrite.
3. Reconstruct the current project truth from evidence, not filenames or recency alone.
4. Assign each old source one role: current authority, supporting evidence, historical source, or unresolved conflict.
5. Put its exact path and role into `INDEX.md`; add handoff-specific mappings to `handoffs/INDEX.md`.
6. Populate the current view with provenance. Mark unknowns instead of filling gaps.
7. Validate structure, then conduct blind local recovery.

## Mature or specialized projects

A mature native system can remain the detailed owner of a specialized record. Savenow still becomes the universal entrance.

Example:

- `_savenow/CHECKPOINT.md` owns the cross-project current overview.
- `operations/current-status.md` remains the detailed service-status record in this hypothetical example.
- `_savenow/INDEX.md` names that dependency, its authority boundary, and its freshness rule.

This is integration, not copying. There must be one declared current writer for each responsibility. If that cannot be established from evidence, record the conflict and do not consolidate the affected field.

## Multiple workstreams

A project may have several simultaneously valid workstreams. Each receives a stable `W-YYYYMMDD-NNN` ID and one status:

- `active`: work may continue under current authority;
- `waiting`: blocked on a named human decision or external fact;
- `parked`: intentionally not current, with a return condition;
- `done`: completed with evidence;
- `superseded`: replaced by a named workstream or decision.

Each effective workstream has exactly one current breakpoint and next gate. The project itself need not have one global next action.

## Save transaction

A save is a consistency transaction:

1. read all current-view files;
2. reconcile the new event against existing facts and decisions;
3. update the relevant workstream and handoff;
4. update durable memory only if the change is durable;
5. append a changelog event only if the real state changed;
6. archive and index only history directly displaced by this save; broader memory governance waits for explicit `restme`;
7. validate all references and IDs;
8. leave conflicts explicit rather than forcing a pass.

## Project-wide memory governance

`restme` is the explicit maintenance action for assessing every memory-bearing document, separating effective current truth from durable memory, re-verification items, superseded records, history, and conflicts, then reorganizing the existing framework reversibly. It does not create a second memory directory. A project-local `GUIDE.md` must contain enough of this method for an AI without the global Restme skill to carry it out safely after the user invokes `restme`.

## Upgrade from earlier Savenow versions

- Preserve old IDs, timestamps, content, and paths until indexed replacements exist.
- Merge `DECISIONS.md` and `LESSONS.md` into labeled sections of `MEMORY.md` without weakening evidence or supersession links.
- Convert a single `_savenow/HANDOFF.md` into an indexed handoff and connect it to a workstream.
- Add the mandatory `GUIDE.md`.
- Remove duplicate current-truth files only after their destinations are complete and traceable.
- The upgrade itself is not a business event unless it changes how the project is governed.

## Authority boundary

The current user instruction outranks earlier user rulings; verified project/runtime evidence outranks model summaries; model output never creates authority. A past todo, authorization, or completion statement is historical evidence only. Saving memory never authorizes acting on the saved task.

## Restore contract

A successful local-only restore begins with a fresh supported AI at the project root, without naming Savenow or a file path in the prompt. It discovers the root entrance through a thin startup adapter, then can answer:

1. Who owns and uses this project?
2. What real problem and value does it serve?
3. How is the project organized, and which files are authoritative?
4. What workstreams are effective now, and where is each stopped?
5. What is confirmed, inferred, unknown, decided, authorized, and proved complete?
6. What mistake must not be repeated?
7. What may the new AI do now, and what still requires the owner?

If these cannot be answered without the old chat, the system is incomplete even if validation passes.

Provider adapters are replaceable integration. Codex and Cursor can use root `AGENTS.md`; Claude can use root `CLAUDE.md`. If another AI does not automatically load either file, local memory cannot force discovery until an equivalent thin adapter is added for that provider. That adapter must route to `SAVENOW.md`, never fork the memory model.

## Provider discovery and verification

Startup integration depends on the host. Use the host’s documented project-instruction file to route to `SAVENOW.md`; local files cannot force an unsupported host to load them. Check current official documentation and run a fresh recovery check when adopting a new host or after a relevant upgrade.

- [Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Cursor rules](https://cursor.com/docs/rules)
- [Claude Code memory](https://code.claude.com/docs/en/memory)

Documentation support is not proof that every client or model will resume correctly. Public example evidence is recorded separately in this package; private historical runs are not published as independently reproducible evidence.
