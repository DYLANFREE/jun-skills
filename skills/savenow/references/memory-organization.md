# Memory organization and compaction

## Two layers, one truth

Savenow separates a short current view from complete indexed history:

- Current view: `PROJECT.md`, `CHECKPOINT.md`, `MEMORY.md`, recent `CHANGELOG.md`, and active handoffs.
- History: superseded handoffs, older events, retired decisions, and preserved legacy sources.

Moving content to history must not erase it, weaken provenance, or leave it undiscoverable. The current file states the current truth; the index explains where the full chain lives.

There are two maintenance scales. A `savenow` transaction may move only records directly displaced by the new breakpoint. A project-wide review and reorganization occurs only after the user explicitly invokes `restme`; those broader rules live in the Restme skill and in the project-local `GUIDE.md`.

## Stable identifiers

- Workstream: `W-YYYYMMDD-NNN`
- Handoff: `H-YYYYMMDD-NNN`
- Decision: `D-YYYYMMDD-NNN`
- Lesson: `L-YYYYMMDD-NNN`
- Event: `E-YYYYMMDD-NNN`

Never reuse an ID. A changed judgment supersedes an earlier item; it does not silently rewrite it.

## Handoff lifecycle

Detailed handoffs live under `_savenow/handoffs/` and are listed in `_savenow/handoffs/INDEX.md`. Current files use `handoffs/current/`; completed and superseded files use `handoffs/archive/YYYY/`. Create these subdirectories only when they contain real records.

- One workstream may have one current handoff.
- A new handoff for the same workstream supersedes or archives the old one.
- `waiting` and `parked` handoffs remain indexed and retain their return condition.
- Completed handoffs keep completion evidence before archival.
- Legacy handoffs retain original paths or exact preserved copies and provenance.

## Compaction triggers

Any of these may justify one short reminder to invoke `restme`; they do not authorize automatic project-wide compaction:

- `CHECKPOINT.md` begins carrying historical narrative instead of current state;
- `CHANGELOG.md` has more than 12 recent material events;
- `MEMORY.md` requires scanning many superseded items to find effective decisions;
- a handoff contains several finished phases unrelated to the next gate;
- indexes no longer reveal the destination of moved material quickly.

## Compaction method

On explicit `restme`, or for the single record directly displaced by an authorized `savenow` save:

1. Identify the effective current statement and the full evidence chain.
2. Keep the effective statement, ID, provenance, and supersession link in the current view.
3. Move the full older record to a dated file under `history/` or to an archived handoff.
4. Add the exact destination and covered IDs to the relevant index.
5. Verify that searching by ID, business keyword, old filename, or workstream finds the record.
6. Validate before considering the compaction complete.

## Original-entry understanding and reuse summaries

仅用于已经获准的记忆整理，不扩大 savenow 或 restme 的操作权限。

完整历史先保全、再索引。在被缩短的原文档或原有阅读入口留下足够理解的短摘要：发生过什么、留下什么结论及其当前状态、何时可以参考与关键适用限制、完整记录在哪里。不要只留下「已归档」和一个裸链接，也不要在每个入口复制整段历史。

如果整个交接文件已按生命周期移走，就在原有索引入口保留这段摘要和去向，不另造一份竞争当前状态的交接。仍有效的规则和未解决冲突不能因为年代久而退出当前层；复用条件或做法缺少证据时如实说明，不自行补齐。

整理后检验：新 AI 不读历史也能明白当前问题及过去做过哪些相关工作；遇到相关新问题，能沿原入口找到完整依据和做法，判断是否适用，而不是照搬旧授权或旧结论。savenow 仅处理本次断点直接取代的内容，全工程整理仍由明确 restme 触发。

## Conflict handling

Do not select a winner because a file is newer or better written. Record:

- the two claims;
- their sources and dates;
- which current field or action they affect;
- what evidence or human ruling can resolve them;
- which workstream must stop meanwhile.

Unaffected workstreams may continue if authority and dependencies are independent.

## What not to save

- the full chat transcript;
- speculative conclusions presented as facts;
- routine activity with no change in state;
- secrets or credentials;
- obsolete todos without their historical status;
- model confidence as completion proof;
- an authorization broader than the user actually gave.
