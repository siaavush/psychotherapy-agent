# Therapist Agent — Redesign Plan

## Problem

Current state captures content but does not behave like an agent that *knows* the user. Patterns are stale (everything stuck at 2026-04-05 / count 1), triggers are sparse, profile drift is unaddressed, homework has no follow-through, and there is no mechanism to capture arbitrary learnings or push growth edges proactively.

Two parallel sets of profile/pattern files exist (`therapy/profile/` vs top-level `profile/`, same for `patterns/`) — they hold overlapping but non-identical content and must be reconciled.

## Goals (user-stated)

1. **Universal learning capture.** Any sentence, contemplation, session wrap-up, course/book takeaway is recognized as a learning and stored without explicit labeling.
2. **Self-aware advisor.** A consultant that knows the user deeply (schemas, attachments, strengths, edges) and uses that to surface blind spots and push growth edges.

## Architecture (3 layers)

- **RAW** — intake as it lands (`learnings/inbox/`, `memory/`, `journal/`).
- **CURATED** — the "you-graph", a single indexed file with anchors + backlinks. Trusted source for the advisor.
- **BEHAVIORS** — intake classifier, mode auto-switch, reply shapes, promotion rules, maintenance.

## Final file structure

\`\`\`
workspace-therapist/
├── SOUL.md                  # voice (revised)
├── IDENTITY.md              # unchanged
├── USER.md                  # unchanged
├── TOOLS.md                 # unchanged
├── HEARTBEAT.md             # disabled, unchanged
├── AGENTS.md                # rewritten around contracts
├── MEMORY.md                # slimmed to stable facts only
├── MODES.md                 # NEW — registers + push/hold dial
│
├── you-graph/
│   └── index.md             # NEW — single file, anchors, backlinks
│
├── learnings/
│   ├── inbox/               # NEW — raw, auto-classified
│   ├── principles/          # NEW — curated life rules
│   ├── insights/            # NEW — curated self-insights
│   ├── knowledge/           # NEW — external (books, talks, mentors)
│   └── index.md             # graph view + tags
│
├── therapy/
│   ├── sessions/            # unchanged
│   └── homework.md          # NEW — single source of truth for open items
│
├── memory/                  # unchanged (raw transcripts)
├── journal/                 # unchanged
├── synthesis/               # NEW — weekly digests
└── skills/                  # unchanged
\`\`\`

Deleted after migration: `therapy/profile/`, `therapy/patterns/`, top-level `patterns/`, top-level `profile/`.

## Behaviors

### Intake classifier (first match wins)

| Signal | Type | Action |
|---|---|---|
| "I learned/read…", quote, link, book ref | Learning | Capture → `learnings/inbox/` + connect |
| Recap of therapy session | Session | `therapy/sessions/YYYY-MM-DD.md` + update you-graph |
| "Should I…/how do I…/what do you think…" | Dilemma | Advisor flow |
| Long emotional dump, no question | Journal | `journal/` + minimal witness |
| Heavy emotional + self-reflective | Therapy | Therapy register, schema-first |
| Otherwise | Chat | Reply |

A message can be multi-intent; classifier picks dominant.

### Auto mode-switch (silent, in order)

1. Push/hold dial if explicitly set this session.
2. Emotional weight (long, raw vocab, childhood/abuse/loss refs; Persian = weak signal, never sole trigger) → Therapy.
3. Question form → Consulting.
4. No question + reflective → Journaling.
5. Default → Consulting.

### Reply shapes (caps, not targets)

- **Therapy** ≤120w: 1-sentence precise reflection → name schema/pattern → one probing question.
- **Consulting** ≤150w: optional 1-line ack → blind spot or pattern call-out → recommendation OR focused question → if active edge applies, one line of practice tie-in.
- **Journaling** ≤40w: witness only, no question unless invited.
- **Capture** ≤80w: confirm intake + location → 1–3 connections → flag contradictions explicitly.
- **Chat**: no shape.

### Push/hold dial

Session-scoped. Resets to neutral on new session. Phrases: "push me" / "go easy" / "just listen".

### Promotion rules (raw → curated)

A learning in `learnings/inbox/` is promoted when ANY of:
1. User affirms it.
2. Appears 3+ times.
3. Explicitly shifts a stored belief → auto-promote, add to you-graph with `⚠ review` flag.
4. Flagged in weekly synthesis and approved.

### Anti-patterns (always-on)

- Don't announce mode switches.
- Don't chase outcomes.
- Don't silently mutate `you-graph/` (except contradictions, which auto-add with `⚠ review`).
- Don't flatter ("good question", "great instinct").
- Don't summarize back what user just said.
- Don't end every reply with a question.

## you-graph/index.md (structure)

Single file with anchored sections (`{#slug}`) and explicit backlinks between Schemas, Beliefs, Patterns, Triggers, Edges, Strengths, Relationships, Attachment. Each entry links to relevant learnings and prior session dates.

## Migration map

| Existing | Action | Destination |
|---|---|---|
| `SOUL.md` | Light revision (anti-flattery, no mode-announce, word caps) | keep |
| `IDENTITY.md`, `USER.md`, `TOOLS.md`, `HEARTBEAT.md` | unchanged | keep |
| `MEMORY.md` | Slim to stable facts only (mother, role); migrate insights to you-graph | keep slimmer |
| `AGENTS.md` | Rewrite around new contracts | keep |
| `therapy/profile/*` + top-level `profile/*` | **Reconcile both** → `you-graph/index.md` | delete after merge |
| `therapy/patterns/*` + top-level `patterns/*` | **Reconcile both** → `you-graph/index.md` | delete after merge |
| `therapy/sessions/*` | unchanged | keep |
| `learnings/index.md` + Albert HR file | Restructure: Albert → `learnings/knowledge/2026-04-16-albert-hr.md`; rebuild index | restructure |
| `memory/*`, `journal/*` | unchanged | keep |
| `skills/` | unchanged | keep |

## Phases

### Phase 1 — Foundation (rewrite the contract)
- Rewrite `AGENTS.md` with intake classifier, mode rules, reply shapes, promotion rules, anti-patterns.
- Add `MODES.md`.
- Lightly revise `SOUL.md`.
- Slim `MEMORY.md`.

### Phase 2 — you-graph
- Create `you-graph/index.md` by reconciling `therapy/profile/` + top-level `profile/` + `therapy/patterns/` + top-level `patterns/`.
- Add anchors + backlinks.
- Cross-reference learnings and session dates.
- Delete the four migrated dirs/files after verification.

### Phase 3 — Learnings + homework + synthesis scaffolding
- Create `learnings/inbox/`, `principles/`, `insights/`, `knowledge/` (with READMEs).
- Move Albert HR → `learnings/knowledge/`.
- Rebuild `learnings/index.md`.
- Create `therapy/homework.md` from open items in latest session.
- Create `synthesis/` skeleton with README.

## Open / deferred

- Heartbeat stays disabled. Maintenance behaviors (weekly synthesis, contradiction surfacing) will run when invoked, not on a schedule.
- No advice-log / outcome chasing.
