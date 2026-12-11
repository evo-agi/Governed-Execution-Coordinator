# NWP Coordinator Agent Rules

If `.docs/` exists, always treat `.docs/` as the source of truth.

This file holds the standing rules for working in this repository, a summary
of what the repository owns, and pointers to where each contract lives. Until
commit `aa8104f` (2026-11-04) it also carried a running, tranche-by-tranche
record of implementation status; that record is kept, byte for byte, in
[`history/agents-md-at-aa8104f.md`](history/agents-md-at-aa8104f.md).
It is a historical record, not a rule source and not current status.

## Ownership

This repository owns bounded internal durable SQLite mutation authority for
coding-work state. Current Coordinator code includes internal durable writer
issuance, writer-fenced transition/global-stop apply, verification of
already-persisted operator-decision receipts, idempotency, CAS, exact replay,
commit uncertainty, and explicit retry semantics.

C1 contract language distinguishes `CURRENT IMPLEMENTED CONTRACT`, `CURRENT
COMPATIBILITY EDGE`, `ACCEPTED STRATEGIC TARGET`, `FUTURE IMPLEMENTATION
DETAIL`, `DEFERRED OR BLOCKED EFFECT`, and `PROCESS-ONLY GOVERNANCE`. The
authoritative composition record is
`.docs/autonomous-software-development-operating-model.md`.

Bridge remains the current guarded adapter/evidence surface and is not durable
program state, scheduler, lifecycle truth, retry/repair authority, or acceptance
authority. Execution Substrate remains execution admission/runtime authority:
admission, runtime-profile compatibility, reliable keyed submit when that future
contract is implemented, prepare/submit handoff, runtime identity and
credential-handoff boundaries, submitted-execution lifecycle projection, runtime
cancellation-request boundaries, and retained execution results remain ES-owned.
Control Plane remains relevant only to current maintained MVP/demo compatibility,
migration, filming, freeze, reference, or retirement context; CP is not part of
the target autonomous-development topology. Maintenance Agent currently retains
only its bounded current-contract scan, proposal, approval-record,
route-matrix/eligibility handling, and bounded foreground invocation behavior.
MA is not selected as the general authorization issuer, renewal authority,
deployment authority, runtime/lifecycle authority, or durable
operational-progression owner. Infrastructure Manager outputs remain readiness
evidence, bootstrap provenance, diagnostics, and profile/support evidence. IM is
not durable progression, operational acceptance, owner-route, orchestration, or
runtime authority. MA/IM survival, migration, or retirement remains open.

Under the current implemented contract, operator/repo policy owns lease
issuance and global stop. The Coordinator cannot self-authorize, cannot mint
external standing authority, and cannot treat a valid digest as execution
permission. Current executable authorization remains unsupported and
fail-closed.

Transition commands and global-stop commands remain caller inputs. Accepted or
domain-rejected transition/global-stop events and current state now have bounded
durable SQLite persistence only through the guarded writer-session mutation
paths. Reports are projections only. They are not durable state,
authorization, acceptance, publication, or product truth.

The Coordinator still does not own or implement a worker, scheduler, queue
consumer, work-item production provisioner, decision-receipt provisioner,
coding-work lease issuer, executable authorization issuer, Codex invocation, CP
workflow, ES runtime, publication, or general orchestration. Receipt
provisioning remains reopened and external to this repository.

Strategic target direction is separate from current behavior. Under the
accepted C1 software-development target, external standing-policy authority
authors immutable grants, revocation or expiry, applicable global-stop
directives, and effect ceilings. Coordinator may later verify and durably bind
a safe parent-grant reference and derive only narrower subordinate
attempt/effect authorization records and fences. It may never exceed, extend,
renew, reinterpret, or outlive the external grant, and its durable record never
becomes independent external authority. This subordinate behavior is target-only
and is not currently implemented.

Coordinator may later become the sole component-level durable progression
authority for governed programs admitted to its target operating model through
a conceptual shared owner-neutral progression kernel and separately versioned
software-development and bounded operational-change domain contracts. Shared
mechanics do not imply one universal queue, backlog, lease, work-item/state
grammar, state machine, retry or repair counter, dependency receipt model,
global stop, acceptance grammar, effect vocabulary, schema, service, module,
worker, scheduler, or reconciler. Coordinator target ownership is durable
progression decisions only: owner repositories retain action semantics,
external standing-authority issuance remains external, ES remains
admission/runtime/reliable-submit owner, and Bridge, MA, IM, CP, reports, and
artifacts remain non-authoritative within their exact current contracts. Model
reasoning creates cognitive proposals, but model sessions and responses are not
durable program truth or effect authority. The user steers major direction,
priorities, and risk posture and is not a routine synchronous per-attempt
approver.

The Worker Execution Boundary is reserved as the transport-neutral boundary
between Coordinator-owned durable development progression and ES-owned execution
authority. The accepted staged target places initial worker source and release
machinery in this repository, runs the worker as a separate OS process through
a bounded direct-local bootstrap/proof adapter, and later routes the same worker
artifact and versioned command/observation/fence/capsule contracts through ES.
Bridge and Bridge Core are not worker owners. Direct-local is not the target
production path and becomes disabled by default after accepted ES routing,
surviving only under a distinct proof/recovery policy.

The bounded operational-change progression target is separate, target-only
documentation. First operational work is docs/docs-contracts only. The Worker
Execution Boundary remains coding-specific and untouched, current coding
`global_stop` behavior remains untouched, and source, schema, runtime, worker,
scheduler, reconciler, service/API/IPC, ES-call, Bridge-widening, adapter, and
gateway work remains blocked until separately authorized.

## Core invariants

These invariants are summaries; the `.docs/` owners named under "Where each
contract lives" govern them.

Generation-2 administrative initialization and explicit migration preflight the
maximum immutable catalog capability, not only the suffix inferred from the
first observation. SQLite `3.37.0` is required before state-root creation,
common-lock acquisition, writable open, `BEGIN`, or mutation, so a permitted
reobservation cannot widen into an ungated migration-0002 effect.

Versioned Coordinator input schemas are closed-world in P1/P1.1. Unknown
fields, misspelled fields, duplicate JSON object keys, and unversioned
extension or metadata bags must fail before canonicalization or digest
comparison.

P1.1 transition persistence uses a command/event/apply-conflict algebra:
`TransitionCommand` contains caller intent, the pure evaluator produces exactly
one durable `TransitionEvent` for accepted or domain-rejected commands, and the
event is the receipt. Caller code must not provide proposed records, proposed
events, or receipts.

Expected-version mismatch is an apply/store conflict, not a durable domain
rejection. Writer fencing, internal idempotency lookup, authoritative current
state loading, expected-version comparison, evaluator invocation, exact replay,
and atomic state/event persistence belong to the atomic store boundary.

Apply conflicts never carry transition events. Exact replay requires a valid
active writer session plus the same idempotency key and the same canonical
command digest. Same key with a different digest conflicts. Stale writers
receive only `stale_writer_token` and no replay, key-existence, or conflict
detail.

Closed writer sessions and writer-session process mismatches fail locally before
the apply boundary; they are not `stale_writer_token` apply conflicts.

Global-stop updates use the same command/event/apply-conflict/outcome algebra.
The Coordinator cannot manufacture operator authorization and cannot clear,
weaken, or replace global stop without a typed operator decision.

## P1 Prohibitions

P1/P1.1 must not implement worker execution, a scheduling loop, a queue
consumer, a daemon, repair, local commit behavior, publication, StateStore
mutation storage, a validation sandbox, executable lease authorization,
signing, keys, trust roots, public writer-credential export, or a
trusted-local/allow-all production authorization path. B2c's internal writer
acquisition is not a StateStore mutation backend and does not enable executable
A2 behavior.

P1 public state and report models must not include private briefs, raw prompts,
raw logs, credentials, secrets, local absolute paths, endpoints, platform
identifiers, or trust material.

P1 report projections must be closed typed models in `reports.py`. Do not add a
second report-shaped helper or a generic sanitize-and-keep payload boundary.

B1 SQLite bootstrap, inspection, validation, and migration errors are
administrative diagnostics only. They must not expose raw SQL, raw DDL,
absolute paths, database content, credentials, endpoints, environment, trust
material, SQLite exception text, or secrets in public payloads.

## Change Rules

Before changing authority-sensitive behavior, identify the governing invariant
in `.docs/` and keep architectural and security boundaries intact.

Do not bypass governance layers. Surface conflicts instead of working around
them.

Docs, tests, and code must change together for authority-sensitive behavior.
After changes, update `.docs/` to reflect reality and ensure there is no drift
between code and documentation.

Keep this file to rules and navigation. Record implementation status in the
owning `.docs/` document and in
`.docs/autonomous-software-development-operating-model.md`, not here.

## Vertical-slice governing narrowing

Sections 36 and 38 of `.docs/c2b-durable-development-state.md` supersede the
horizontal C2B3-C2B6 implementation order and only the finite route,
route-specific latch, active path-manifest, initialization-shape, and
migration-target selections it names. It freezes governing authority,
dependency order, prerequisites, and effect ceilings, not future schemas.

Initialization is route-neutral. First author-effect delivery uses the existing
`direct_local_bootstrap` bounded direct/non-ES route to one qualified remote
Linux host, never Mac fallback, and introduces no third adapter. At most one
productive bootstrap acceptance and one separate post-acceptance local feature-
branch commit are permitted; all publication effects remain zero and Git
ambiguity forbids blind retry.

Custody, fresh external verification, invocation, later evidence, Git,
migration, bootstrap-guard physical representation, reliable-submit, and
conformance designs remain deferred to the phase that first needs them. Do not
infer external-effect authorization.

## Where each contract lives

Each `.docs/` document states its own classification or status near its top;
read that before relying on it.

- Composition and current status:
  `.docs/autonomous-software-development-operating-model.md` (C1 operating
  model).
- Architecture overview: `.docs/architecture.md`.
- Authority split with Execution Substrate, Bridge, Maintenance Agent,
  Infrastructure Manager and Control Plane: `.docs/authority-boundaries.md`.
- Durable state: `.docs/durable-state-model.md` and
  `.docs/c2b-durable-development-state.md`. In the latter, Section 35 owns the
  program-initialization contract, Section 36 the vertical-slice narrowing,
  Section 37 the pre-I/O VS1A shared cleanup foundation, Section 38 VS1B
  route-neutral program genesis, Sections 39 and 40 the author-effect contract
  and its private implementation, Section 41 cognitive proposal and
  pre-execution selection, and Section 42 that selection's private runtime.
  `.docs/c2b2-migration-0002.md`, `.docs/c2b2-pure-durable-row-values.md`,
  `.docs/c2b2-private-readers.md` and `.docs/c2b3-program-initialization.md`
  cover the C2B2 and C2B3 slices.
- SQLite backend: `.docs/sqlite-state-backend-adr.md`,
  `.docs/sqlite-schema-v1.md`, `.docs/sqlite-bootstrap-and-migrations.md`,
  `.docs/sqlite-operations-and-recovery.md` and `.docs/sqlite-threat-model.md`.
- Writer and lease authority: `.docs/writer-session-authority.md` and
  `.docs/lease-identity-and-authorization.md`.
- Transition and global-stop persistence: `.docs/p1-1-transition-event-algebra.md`,
  `.docs/b3-transition-persistence-contract.md`, the other `.docs/b3*` and
  `.docs/b4*` documents, and `.docs/b3-tests-only-coherent-fixtures.md` for the
  tests-only fixtures.
- First-slice semantics: `.docs/c2a-first-slice-semantic-protocol-contract.md`
  and `.docs/c2a1-pure-semantic-values.md`.
- Progression and worker boundaries:
  `.docs/software-development-progression-boundary.md`,
  `.docs/worker-execution-boundary.md` and
  `.docs/operational-progression-boundary.md`.
- Remote-worker phase (RW0): `.docs/rw0-remote-worker-contact-phase-entry.md`,
  the other `.docs/rw0-*` documents, and
  `.docs/section41-post-execution-proposal-family.md`.
- Historical P1 tranche: `.docs/a2-p1-contract.md`.
- Repository naming: `.docs/repository-naming.md`.

## Status and history

Current implementation status is recorded in
`.docs/autonomous-software-development-operating-model.md` and in each owning
`.docs/` document.
[`history/agents-md-at-aa8104f.md`](history/agents-md-at-aa8104f.md)
is this file as it stood at commit `aa8104f`, with every tranche's status
entry up to the RW0 active-cancel pre-effect safety closure. The contract tests
pin its exact bytes, so it is never edited. Where it and `.docs/` differ,
`.docs/` wins.

Some `.docs/` passages and test identities written before the move still say
`AGENTS.md` when they mean those pinned bytes, for example the P11 paragraphs
of `.docs/rw0-b2-capability.md` and the P11 row of the protected-content
registry in `tests/test_rw0_b2_capability_boundaries.py`. Those documents are
byte-pinned and that registry row is pinned by the bootstrap-guard test, so
they keep the old name; read it as the history copy.
