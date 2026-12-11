# NWP Coordinator Agent Rules

If `.docs/` exists, always treat `.docs/` as the source of truth.

This file holds the standing rules for working in this repository, a summary
of what the repository owns, and pointers to where each contract lives. At
commit `aa8104f` (2026-11-04), the last before this split, it also carried a
running, tranche-by-tranche record of implementation status; that record is
kept, byte for byte, in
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

## Pre-I/O VS1A cleanup invariant

Section 37 of `.docs/c2b-durable-development-state.md` is subordinate to the
unchanged Sections 35 and 36. The selected private mechanism constructs one
controller-exclusive connection scope before resource publication, requires the
exact scope-token activation acknowledgment before COMMIT, and lets the
resource select the actual successor under its lifecycle lock from immutable
controller facts and current disposal posture. The controller must not
precompute the actual successor. One lifecycle assignment is the publication
linearization point. Raw aliases clear only after exact publication
acknowledgment, while scope use is invalid immediately after assignment. QU/QK
retain the exact unproved connection and slot; PU/PK retain a connection-free
proof and no connection.

Normal exact-object `close()` return is the sole closure proof. Failure or
process control permits a later close of that same object only while proof is
absent; C2 forbids another close. Do not add `in_transaction`,
`ProgrammingError`, message matching, SQL, reopen, or reconstruction as proof.
The retained-custody owner must call the exact base close directly. The generic
transaction cleanup helper is not a proof owner, and no caller-supplied
successful callback may mint proof.

Keep resume-if-close-proved-and-still-eligible and cleanup-required as monotonic
pre-close policies; field-free `ResumeActive` is post-proof only. Disposal
before publication strengthens policy, and disposal after proof publication
atomically converts resumption to proof-backed cleanup. Classify operation-guard
uses by retained ownership. Transition and global-stop apply are the vulnerable
retained-lease paths and must keep one caller-side process-control envelope that
creates one private immutable exact-object invocation-correlation token before
their nested helpers can admit. Admission must validate the token's exact
resource, PID, and epoch, reject concurrent exact-token reuse, and bind the token
through the exact handle owned by the immutable resource record in the same
condition-protected lifecycle assignment that publishes the record. No
resource-authoritative record may be visible without the exact token binding,
and no binding may appear as admission without its record. Never derive the
correlation from the returned lease, a post-return handle store, thread identity,
state guessing, or a caller Boolean. The envelope must receive compiler-cleanup,
`__exit__`, and `_close()` escapes, including the first traceable opcode of each
internal method; do not claim either internal method protects its own first
opcode. Before poison, validate only the exact token type, its direct resource-
identity slot, and the resource's direct fork-invalid owner-PID sentinel;
acquire the existing condition, directly unwrap the exact current lifecycle
state, require the exact immutable record tuple, and compare the exact token
object by identity. Do not read a lifecycle property or
call `_state_authority`, another project helper, callback, notification, policy
computation, or successor constructor. One exact current-record match must be
followed immediately by direct poison assignment. Only after poison may
`_state_authority` and direct stored token/record/resource fields validate PID,
lifecycle epoch, authority, and record consistency; inconsistency remains
poisoned and fail-closed. Then classify represented incomplete, represented
cleanup-owned, not currently represented, or invalid/wrong resource. Absence proves
neither no admission nor final assignment and must not poison. Invalid, wrong-
resource, stale-detectable, unrepresented, or another operation's token must not
select or poison unrelated work. Classification, detailed record replacement,
successor/cursor construction, and notification must occur only after poison and
cannot reset it. Controller resolution with `_CleanupRequiredAfterResolution`
is represented cleanup-owned. The poison is non-persistent and
monotonic, blocks operation and mutation admission and every admitting successor,
never resets, and allows cleanup toward X. Only then attempt detailed record
cleanup as bounded best effort. After stabilization, use a bounded cycle-aware
sanitizer whose trusted defaults use the base descriptors obtained from
`BaseException.__dict__` for traceback, cause, context, args, and the base
instance dictionary, plus the `BaseExceptionGroup.__dict__` descriptor for
children. Clear each base traceback before reading its other fields. Recursively
follow only `BaseException` values in exact built-in tuple, list, dict keys and
values, set, and frozenset containers; ordinary notes are covered only through
the base dictionary. Never invoke subclass-defined dynamic descriptors,
arbitrary subclass slots, arbitrary user-object attributes, or custom container
iteration. Preserve exact object and cause/context identity, type, args,
`SystemExit.code`, suppression, notes, group children, and ordinary dictionary
content, then bare-reraise; do not use `raise governing` or reconstruct the
exception. Bound one ordinary primary-pass failure and one ordinary replaceable
sanitizer-call failure with a fresh default-bound non-dispatching pass so neither
can replace the outward exception. Do not claim survival of repeated
asynchronous interruption or catastrophic allocation failure. Local
stabilization failure must remain secondary. Preserve wrong-PID and fork-child
non-authority. The `require_usable_for_mutation` guard is a distinct already
fail-closed ephemeral/unbound-lease use. Preserve its last-reference loss and
finalizer-driven X at the reproduced compiler boundary without requiring an
outer envelope or poison; prepare its reachable exit paths as non-admitting. The
resource lifecycle state is the sole owner of one immutable admission record per
operation. The record copies exact resource identity, operation number, PID,
owner thread, and lifecycle epoch and owns the admitted handle, lease weak
reference, finalizer identity, payload-free cleanup fence, retirement phase,
and condition-created acknowledgments. Handle-side binding fields are
compatibility observations only and must never supply authority. Read and
replace the record only under the existing lifecycle condition lock; never
reset cleanup-required or store the exception.

Phase 1 must retain the exact record, validate exact mutation release, record
one preparation acknowledgment, and make or keep the resource non-admitting.
Only plain mutation-active/closing retirement may defensively release its exact
slot; controller close-proved release ownership stays unchanged. A sole cleanup
blocker must use the existing cleanup claim and remain represented through
credential/lock cleanup. Normal retirement has exactly one owner: the live
lease already bound in the resource record. Under the resource condition, that
lease must validate the record and preparation, record local terminality, call
`detach()` on the exact admission-bound finalizer, and record
`EXPLICIT_RETIRED` only from that exact call's successful return. A merely dead
finalizer, `.alive == False`, weak-reference clearing, GC, object loss, or a
caller-built acknowledgment is never normal-retirement evidence.

Finalizer execution, direct invocation, and lease or wrapper loss before
`EXPLICIT_RETIRED` must classify orphan cleanup, keep admission frozen, and use
existing cleanup continuation toward X without restoring Active. Loss after
`EXPLICIT_RETIRED` adds no authority: only the stored phase may finish the
already-authorized publication, and current disposal still wins. Phase 2
directly rechecks the resource-owned record and performs one final lifecycle
assignment under the same condition. That assignment—not Python method return—
is operation-completion authority. Pre-assignment process control keeps the
record represented and cleanup-directed; post-assignment process control
preserves the assigned state as caller response loss. No local or resource
authority mutation may follow the final assignment on the normal path.

Do not reintroduce a broad optional lifecycle snapshot or arbitrary completed-
step set; exact closed variants and finite structural cursors own the relation.
Authority/operations, slot, resolution, custody/proof, cleanup cursor, cleanup
claim, binding/lock, and terminal state must each have one structural owner;
reject cross-wired construction. Allocate exactly one private opaque resource
identity per writer resource and bind it through authority/activity, operation,
slot/frame, controller token, connection custody/retained connection/proof,
every cleanup cursor, cleanup claim, and cleanup state. Compare it only by `is`.
Do not persist, serialize, register globally, export, log, render, or include it
in safe errors; PID/epoch equality is not resource authority.

Construct the operation completion handle, lease, finalizer, lease-loss callback,
and immutable resource record before active publication, with exact idempotent
unwind on every `BaseException`. Bind the record to the exact lease weak
reference and exact finalizer; never reconstruct completion from weak-reference
or finalizer state. Absent and never-published records must reject publication,
while post-assignment internal retry stops at record absence and leaves semantic
response-loss recovery to existing transition/global-stop replay. After exact
successful detach and resource-recorded `EXPLICIT_RETIRED`, but before final
assignment, retain the live explicit lease as a retry owner. If it disappears,
its callback may finish only from the already-stored phase. Explicit resource
close and the session finalizer remain cleanup callers, not normal-retirement
proof owners. Do not add a completion receipt, registry, scanner, or background
service. Cleanup claims use a weak reference to the exact
live `threading.Thread`, never a recyclable integer identifier. Another live
Thread or process cannot steal a claim; a dead owner requires explicit takeover
with a new token and epoch.

Keep the deterministic real-session disposal selector at the exact phase after
mutation release and before operation completion. It must make disposal current
with barriers, preserve the outstanding operation, reject new admission, and
reach X without exposing an intermediate Active state.

Safe-error privacy uses that same supported base-storage and exact-built-in-
container boundary; it does not extend to dynamic subclass descriptors,
arbitrary slots or user-object attributes, or custom iterators. Sensitive
frames return a private disposition carrying one exact content-free store error.
Through each genuine bound transition/global-stop operation guard, clear
prohibited bindings before the outer boundary catches, validates, sanitizes, and
bare-reraises that same object by identity without process-control poisoning;
reject subclassed, malformed, noted, or content-bearing candidates, and never
convert governing process control into the safe-disposition path. Transition and global-stop
privacy probes use separate real cursor-producing idempotency SELECT faults,
really close the exact built-in cursor, and cover cursor, database path and
resolved string, SQL, and parameters by identity and exact built-in value.

After a normal transaction-connection close with no pending explicit disposal
or orphan cleanup, release the mutation and operation and restore the same
wrapper to active. A later explicit transition/global-stop call must use a new
operation lease and fresh connection, applying fresh when no commit occurred or
returning exact replay after an underlying commit. Use the same explicit fresh/
replay/conflict rules for response loss after the final operation assignment.
Never retry automatically or duplicate durable effects. QU/QK retained custody, pending disposal, and
governing process-control cleanup remain non-reusable. Do not generalize
VS1B's fresh-writer recovery gate to old-session reuse or to any claim about an
old resource's terminal state. A fresh concrete writer may recover or replay
only after independent acquisition and writer fencing. In the same process,
H2 registry removal permits that acquisition before old T1; in a different
process, L1 kernel-lock release may permit it before old-process H2 or T1.
Existing transition/global-stop replay remains unchanged.

P0/C1/C2/R1/R2/R3/L1/H1/H2/T1/H3, lock release and descriptor reclamation,
transition/global-stop replay, fork non-authority, and finalizer posture remain
governed by Sections 35 and 37. VS1B changes none of those mechanics. Section 38
owns the private program-genesis mutation and the finite same-/cross-process
acquisition clarification. It adds no schema, migration, public surface, worker,
scheduler, service, model, Git, Bridge, ES, network, or publication behavior.

The B3c1a contract-projection test retains its existing node ID and replaces
only the obsolete post-GC Active expectation: loss before `EXPLICIT_RETIRED` is
`ORPHANED`, non-admitting, cleanup-owned, and eventually X. The B3c1b test-file
change is explicit test-owned SQLite connection-lifetime
hygiene only. Setup and ledger ownership must close the exact connection on
every setup, expected-error, assertion, and cleanup exit. Preserve its rollback-
only result, fencing, mutation-slot, and error-precedence semantics; use no
warning suppression.

The B3c3 test-file change is only a private rollback-only regression adaptation
to the selected close-proof owner. It observes and delegates to the sealed
retained-custody proof owner, never the generic cleanup helper; preserves no
COMMIT, no commit-unknown result, ordinary rollback-only ordering, and close-
unproved custody until explicit cleanup; and adds no result, durability, public,
or authority widening.

The unchanged B2b issue remains pre-existing test-resource hygiene and is not
VS1B authority or behavior. Do not suppress its warning or change its
semantics. The committed VS1A B3c1a contract replacement and B4b
zero-Coordinator-frame privacy contract remain unchanged.

Keep production-causal runtime cases, compiled complete-module source mutants,
and secondary AST/source guards as distinct evidence classes. The shared-
foundation test is their owning surface and owns one literal tuple as the sole
focused-selector inventory. Compute report counts from those selected node IDs;
do not repeat mutable totals as architecture. Every source mutant must use an
external source copy, parse, compile, import the complete writer module, reach
the intended production path, fail causally, and leave the live repository
unchanged. Every runtime case must assert its production seam was reached; the
two direct-finalizer cases target the orphan-mark and cleanup-successor seams.
Exact commands, warning counts, overlaps, and validation-group file inventories
belong to the implementation and audit reports. Give no causal credit to a
duplicate, no-op, or unreached owning seam.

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
