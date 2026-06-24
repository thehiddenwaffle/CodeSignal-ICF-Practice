# Coding Test Design Playbook

This document captures the design conventions established while building the
`stocks/` ICA-style practice test, so a future request like "make another
coding test based on airplane scheduling" can be turned into a fully-formed
test following the same structure without re-deriving these decisions.

It's based on the whitepaper PDF in the repo root,
`Industry-Coding-Skills-Evaluation-Framework-CodeSignal-Skills-Evaluation-Lab-Short.pdf`
("Industry Coding Skills Evaluation Framework", CodeSignal Skills Evaluation
Lab), plus the specific conventions the user layered on top of it during
this session. Read that PDF directly (including its Appendix sample task)
before designing a new topic if any of the summaries below feel
insufficient for the domain at hand.

## 1. Overall shape: one topic, four progressive levels

Each coding test is a **topic** (e.g. `stocks/`, and a future
`airplane_scheduling/`) living as a top-level directory in the repo. A topic
models one domain end-to-end through exactly **4 levels** of increasing
difficulty, where each level adds new methods/features on top of the
previous levels' state and methods — nothing from an earlier level is ever
removed or broken by a later one. Across the whole topic, all 4 levels
together are scoped to be completable by a strong candidate in about
90 minutes, with roughly 110-160 total lines of solution code.

The whitepaper's own per-level scope guidance (Section "Building ICA
Tasks", pages 6-8), which should be used directly when scoping a new
topic's levels:

### Level 1

What it should be: general programming ability and basic data structures.
Expect 3-4 simple methods, ~10-15 minutes of candidate time, ~15-20 lines of
code.

- Can include: basic implementation (conditions, loops, type conversions,
  strings, etc); basic data structures (1-2D arrays, lists, hash tables);
  covering corner cases; error handling.
- Should exclude: advanced data structures; advanced implementation; any
  complex algorithms, problem solving, or optimizations.

### Level 2

What it should be: data-processing functions (calculations, aggregations,
exports) layered on Level 1's state, while reusing/encapsulating Level 1's
code. Expect 1-2 additional methods of medium difficulty, ~20-30 minutes of
candidate time, ~30-45 cumulative lines of code (Level 1 + 2 combined).

- Can include: intermediate implementation (data processing, statistical
  functions, etc); processing large streams of data (projection, filtering,
  aggregation, etc); reusing and building on existing code; advanced
  built-in data structures (counters, linked lists, sorted sets, etc);
  manipulating data representations based on commonly used formats (JSON,
  CSV, etc) conceptually, without actually parsing such files.
- Should exclude: complex or niche algorithms (binary search, two pointers,
  dynamic programming, etc); data optimizations; third-party libraries;
  non-built-in advanced data structures; actually parsing data files (JSON,
  CSV, etc).

### Level 3

What it should be: extending and maintaining the Level 1/2 codebase with a
new feature, assessed by how well candidates can refactor or encapsulate
existing functionality to support it while keeping backward compatibility.
Expect 3-5 additional methods of medium-to-advanced difficulty (possibly
including helper methods/classes), ~30-60 minutes of candidate time, ~90-130
cumulative lines of code (Levels 1-3 combined).

- Can include: refactoring/encapsulation techniques to add functionality
  while keeping existing code backward compatible; advanced implementation
  and problem solving without complex algorithms; basic software design
  patterns and principles; advanced built-in data structures (sorted maps,
  linked lists/queues, stacks, etc).
- Should exclude: advanced techniques (concurrency, parallelism,
  distributed computing, etc); complex or niche algorithms (binary search,
  two pointers, dynamic programming, etc); third-party libraries; non-built-in
  advanced data structures.

### Level 4

What it should be: the final extension, implementing 1-2 additional methods
that enhance functionality while staying backward compatible with the
architecture built in Levels 1-3. Difficulty depends heavily on how
reusable the earlier levels' code is. ~30-60 minutes of candidate time,
~110-160 cumulative lines of code (the full task).

- Can include: adjusting previous functionality without regressions;
  advanced implementation and problem solving without complex algorithms;
  refactoring/encapsulation to incorporate additional functionality while
  keeping backward compatibility; optimal software design patterns and
  principles; advanced built-in data structures.
- Should exclude: advanced techniques (concurrency, parallelism,
  distributed computing, etc); complex or niche algorithms; third-party
  libraries; non-built-in advanced data structures.

How this mapped onto `stocks/` specifically, as a worked example to pattern
match against: Level 1 = `create_account`/`buy`/`sell` (basic state +
corner cases); Level 2 = `activity_leaders` (an aggregation/ranking query
over Level 1's accumulated state); Level 3 = `start_transfer`/
`accept_transfer` (a new stateful, time-boxed, multi-step workflow that
required refactoring `Holding` to expose a `remove`-returns-cost-basis
seam so escrow/expiry could reuse it); Level 4 = `add_mutual_fund`/
`check_mutual_fund` (a cross-cutting grouping concept that reads live off
the existing holdings rather than tracking a separate running total).

## 2. File structure

```
<topic>/
  __init__.py                 # empty, makes the topic a package
  solution.py                 # the single, shared implementation — class is always named `Solution`
  run_level.py                # uv-runnable script: `uv run <topic>/run_level.py <n>` runs levels 1..n
  level_1/
    __init__.py                # empty
    README.md                  # problem statement + exact method signatures for this level
    test_solution.py           # unittest tests for this level only
  level_2/  (same shape)
  level_3/  (same shape)
  level_4/  (same shape)
```

Key points:

- `solution.py` holds **one class named `Solution`** containing every
  method across all 4 levels. There is no per-level solution file — all
  levels share and extend the same instance contract. (The user
  specifically renamed an earlier `StockExchange`-style class name to the
  generic `Solution` because "that's what the original exam used.")
- `run_level.py` is a single PEP 723 `uv run`-able script (inline
  `# /// script` dependency block declaring `pytest`) that takes one
  integer argument `n` and runs `pytest` across `level_1` through `level_n`
  using `range(1, n + 1)` — so the level-4 runner doubles as the full
  regression suite. Do not create 4 separate runner scripts; one
  parameterized script replaces them.
- Tests are collected by `pytest` even though they're written with
  `unittest.TestCase` (pytest auto-discovers unittest test cases), so no
  separate test runner is needed.

## 3. Method signatures are a hard contract, defined per level's README

Each level's `README.md` must spell out the **exact method
signature(s)** being introduced or extended at that level — names, every
parameter, and the return type — e.g.:

```
create_account(timestamp, account_id) -> bool
buy(timestamp, account_id, stock_id, qty, cost) -> bool
```

This is load-bearing, not decorative: the test files for that level (and
all subsequent levels) are only allowed to call methods that have been
declared this way in some level's README. If the user's initial prompt for
a method is ambiguous or self-contradicting (e.g. a method that implies
needing an `account_id` parameter but doesn't list one), resolve it with
the user via clarifying questions *before* writing the signature, then
write the corrected signature into the README as the source of truth.

When in doubt about a behavioral edge case (return value on failure,
tie-breaking rules, expiry semantics, validation contract for "can this
input ever be invalid"), ask the user rather than guessing — these
decisions ripple into every test.

## 4. Validation contract: split inputs into "can't happen" vs "must handle"

For every method, classify each parameter as either:

- **Guaranteed valid** — values that can structurally never be invalid
  (e.g. `qty <= 0` or `cost < 0` in the stocks test). The implementation
  does not need to guard against these, and tests should not probe them.
- **Checked but potentially invalid** — values that *can* legitimately fail
  validation at runtime (unknown ids, insufficient held resources,
  self-referential operations like a self-transfer, expired windows,
  already-consumed one-time tokens). These **must** have explicit test
  coverage for both the failure return value and that the failure didn't
  mutate state.

Get this split from the user explicitly per-topic; don't assume it.

## 5. Tests must be 100% black-box

This is the most important and most frequently-corrected rule from this
session: **test files must never reference the internal structure of
`Solution`** — no reaching into dict/list attributes, no instantiating or
inspecting helper classes (`Account`, `Holding`, `Fund`, `Transfer`, or
whatever the topic's internal model objects are called). The only things a
test may touch are:

1. The `Solution` class constructor (`Solution()`), and
2. The public methods listed in the README files, called with the exact
   declared signatures, asserting only on their **return values**.

If a level's intended check would naturally require reading some internal
number (a running balance, a cost basis, a queue position, an internal
ranking score) that no public method exposes yet, that's a sign you need a
**creative indirect verification**, not a sanctioned exception. Concrete
techniques that worked well in `stocks/`:

- **Boundary probing via a mutating method's success/failure.** To confirm
  a hidden quantity equals exactly `N` without reading it, assert that an
  operation consuming `N+1` of it fails and an operation consuming exactly
  `N` succeeds (e.g. `sell` one more share than should be held fails;
  selling exactly the expected remaining amount succeeds).
- **Bracketing a hidden score via a ranking/leaderboard method.** If a
  method exposes a *relative order* over a hidden numeric field (like
  `activity_leaders` ranking accounts by churn), pin down an exact hidden
  value by creating reference accounts whose own contribution to that field
  is fully known (because the test computed it), set just above and/or
  just below the expected value, and asserting the resulting order. Two
  one-sided probes (one above, one below the expected value) jointly prove
  the hidden value sits strictly between them.
- **Using a later level's read-only query method, if it's in scope.** If
  the level under test already has access to a pure query method (like
  `check_mutual_fund` returning an `int`), prefer asserting on its exact
  return value directly — no probing needed. Only resort to boundary/bracket
  probing when no such direct query exists yet for that level.

A practical implication: a level's test file may call methods introduced
in *earlier* levels freely (since the `Solution` instance is shared and
cumulative), but should not call methods from a *later* level except where
already-established precedent does so deliberately (e.g. a Level 2 test
calling Level 3's `start_transfer`/`accept_transfer` specifically to prove
that pending operations don't leak into a Level 2 aggregate — this is fine
because it's testing a property *of* Level 2's method using a later
method as an instrument, not testing the later method itself).

## 6. Test format specifics

- **Framework**: `unittest.TestCase`, not bare `pytest` functions/fixtures.
  ("That's what the original exam used.") One `TestCase` class per level,
  named `TestLevelN`. Shared setup goes in `setUp`, which constructs
  `self.exchange = Solution()` (or topic-appropriate name) and performs any
  baseline `create_account`-equivalent calls common to most tests in that
  class.
- **Imports**: `from ..solution_impl import Solution` (relative import, since
  each `level_n/` is a subpackage of the topic package). Any module-level
  constants a level's tests need (like a time-window constant) should be
  defined locally in the test file rather than imported, if that's how the
  user has been keeping them (the user moved `TRANSFER_WINDOW_SECONDS` out
  of the import and redefined it locally in `level_3/test_solution.py` —
  follow that pattern for new time/threshold constants test files need).
- **Test names are intentionally vague**, not descriptive. Don't name tests
  after what they check (`test_sell_insufficient_shares_fails`). Use a flat
  per-level numbering scheme instead:
  - `test_level_N_basic_M` — straightforward / happy-path coverage.
  - `test_level_N_edge_cases_M` — rejection paths, boundaries, unusual
    sequences, multi-step interactions.
  Numbering is just sequential per category per level (`_1`, `_2`, `_3`,
  ...); it does not need to mean anything beyond "the Mth basic/edge test
  for this level."
- **Tests are monolithic — no blank lines inside a test method body.**
  Every statement in one test method is back-to-back, no blank-line
  paragraph breaks separating "scenarios" within the same method, even when
  a single test checks several related things in sequence. (A blank line
  *between* two `def test_...` methods, or between imports/class
  boundaries, is fine — it's blank lines *inside* a method body that must
  go.) This mirrors the monolithic style of the original exam's tests.
- **Merge related narrow tests into broader ones.** Prefer one
  `test_level_N_edge_cases_M` that exercises several related rejection
  paths or a multi-step scenario over many tiny single-assertion tests.
  Don't fragment everything into one-assertion-per-test; don't over-merge
  unrelated concerns into one test either — group what's narratively
  related (e.g. "all the ways `start_transfer` can be rejected" is one
  test; "the full accept-after-expiry-then-retry sequence" is one test).
- **No comments inside test bodies.** State the assertions plainly; don't
  annotate them with `# why` comments. (The original exam's tests had none,
  despite testing clear scenarios — clarity should come from the
  assertions and structure themselves, not prose.)

## 7. Process for spinning up a new topic

When asked for a new topic (e.g. "make another coding test based on
airplane scheduling"):

1. **Design the 4-level method surface first**, in the same shape as
   `stocks/`: Level 1 = basic state-mutating operations + obvious corner
   cases; Level 2 = an aggregation/query method over Level 1's state;
   Level 3 = a new stateful, possibly time-boxed feature; Level 4 = a
   cross-cutting association/grouping concept kept live against future
   operations.
2. **Ask the user to resolve ambiguous signatures and edge-case behavior**
   up front (return values on failure, tie-break rules, what counts as a
   "guaranteed valid" vs "must validate" input) — don't silently invent
   these, since they're exactly the kind of decision that caused rework in
   this session.
3. **Write each level's `README.md` with the finalized exact signatures**
   before writing any test, since the signatures are the contract the
   black-box tests are written against.
4. **Implement `solution.py`** as a single `Solution` class covering all 4
   levels.
5. **Write `test_solution.py` per level** following section 5 (black-box
   only) and section 6 (unittest, vague monolithic names, no comments,
   merged edge-case tests) above.
6. **Reuse the existing `run_level.py` pattern** (copy it, just point it at
   the new topic's `level_1..4` directories) rather than designing a new
   runner mechanism.
7. **Verify** with `uv run <topic>/run_level.py 4` and fix until green,
   double-checking along the way that no test reached into `Solution`'s
   internals to make an assertion pass.
