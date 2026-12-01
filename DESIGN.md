# arras-energy/arras-tape — package design (draft 1)

Status: decisions 10.1 to 10.9 agreed for the `tape` package in
`arras-energy/arras` (#53), 2026-11-24, and moved here with the package
(arras-energy/arras#91); package decisions (group 1) recorded 2026-11-28.

## Purpose

`arras-tape` is the gridlabd `tape` module for the `arras` engine of Arras
Energy (HiPAS GridLAB-D), as a distribution of its own. It provides the
top-level package `tape`, which registers the classes `player`, `shaper`,
`recorder`, `multi_recorder`, `collector`, `histogram`, `group_recorder`,
`violation_recorder`, `metrics_collector`, `metrics_collector_writer`, and
`multiplayer` and the `tape::` globals when a model loads the module
(`module tape;`), and gives their objects the behavior of gridlabd's
`module/tape` and of the `file` mode of `module/tape_file` in
`arras.runner.Runner` simulations: players and shapers write values into
properties, and recorders and collectors write properties, aggregates,
histograms, violations, and metrics to files or to the run's output.

Excluded: the `arras` engine itself (models, classes, the runner, the
find-expression subset, and the core behavior of `arras._core`), which is
in [arras-energy/arras](https://github.com/arras-energy/arras); the
`memory` and `plot` tape modes and deltamode (10.7).

Reference version: gridlabd `master` at 076e78a (2026-08-16). Every
"Differences from gridlabd" section in the module docstrings is stated
against that commit.

## Decisions settled

Decisions are numbered `MAJOR.MINOR`, as in `arras`. Group 10 keeps the
numbers it had in `arras/DESIGN.md`, so citations of "decision 10.4" in the
code and documentation of both repositories name the same decision; group
1 holds the decisions about this distribution. Numbers are permanent: a new
decision takes the next minor number in its group, and a reversed decision
is edited in place with the date noted rather than deleted.

### 1. Package

| # | Decision |
|---|---|
| 1.1 | The distribution `arras-tape`, in the repository `arras-energy/arras-tape`, holds the top-level package `tape` in `src/tape/` and registers it as the `arras.modules` entry point `tape = "tape:load"` (`arras` decisions 1.13, 1.14). It depends on `arras` only (`arras @ git+https://github.com/arras-energy/arras`, in `requirements.txt`) and otherwise on the standard library. |
| 1.2 | `arras` installs the distribution when a model loads `tape` and no installed package provides it (`arras.model.install_module()`, `arras` decision 6.17); users may install it ahead of time with `pip`. Nothing in this package installs other packages. |
| 1.3 | Tests are fast and self-contained: no network, no credentials, no gridlabd install; the suite finishes in about 15 seconds. The repository `conftest.py` turns `arras` module installs off. Coverage is reported but has no threshold. The README examples and the module docstring examples run as doctests. One ported autotest (`test_player_buffer.glm`) loads `module assert;`, so `arras-assert` is a test dependency, installed by CI with `--no-deps` and not listed in `requirements.txt`. |
| 1.4 | Python 3.12 only (`requires-python = "== 3.12.*"`), as `arras`. CI pins `ubuntu-24.04` and Python 3.12, installs the package non-editable (with `arras` from its `main`), checks `MANIFEST.md`, runs pylint (informational) and the tests with coverage, and runs weekly as well, because `arras` changes without a push here. |
| 1.5 | Documentation is pdoc from the docstrings, published with the coverage report at https://arras-energy.github.io/arras-tape after Validation passes on `main`. The docstring style is `arras`'s (decision 1.7 there): Syntax, a spec-style Description, Examples with real output, Caveats, Differences from gridlabd, References. |
| 1.6 | Validation compares the classes the package registers with the classes gridlabd's C++ source publishes, extracted by a script (`src/tape/_validate/extract_classes.py`) into `src/tape/_validate/data/gridlabd_classes.json`, since there is no gridlabd build to run `--modhelp` (10.9); the differences found are recorded in `src/tape/_validate/README.md` and checked by a test, so a change in the class definitions shows up as a test failure. Behavior is validated by the ported gridlabd autotests and gridlabd's own outputs (10.9). |
| 1.7 | The package moved from `arras` (`src/tape/` at `arras` commit 03cb66c, 2026-11-28, arras-energy/arras#91) without its git history, which stays in `arras`. |
| 1.8 | The gridlabd core behavior that `tape._common` held and that `pypower`, `powerflow`, and `commercial` also use (C formats, unit conversion, local time, `Prop`) stayed in `arras` as the private `arras._core` (`arras` decision 1.16). `_common.py` imports it and re-exports its names, so the class modules import every helper from `_common`; `TapeError` is `arras._core.CoreError`, so the errors of `Prop` and of the conversions are tape errors. `runner()` and the `gl_*()` message functions stay in `_common.py`, with the message that names `tape`. |
| 1.9 | The data dictionary of the module's classes is generated, not written: `.github/datamodel.py` loads the module named by the `arras.modules` entry point into an empty `arras.model.Model` and writes `DATAMODEL.json` (the module globals and, for each class in registration order, its parent, Python class, summary from its module docstring, pass configuration, TRL, event handlers, and published properties with type, unit, keywords, access, flags, default, description, and, for `object` properties, the classes referred to) and `DATAMODEL.md` (Mermaid class diagrams: an overview of inheritance and references, then the classes with their properties, split by `GROUPS` when a diagram would exceed Mermaid's default 50,000-character limit). gridlabd does not publish the class an `object` property refers to, so `REFERENCES` in the script lists it for every `object` property (`module:class` for another module's class, an empty list for any object); the script fails when an `object` property has no entry, an entry names no `object` property, or a diagram is too large. A default under the user's home folder is written with `~`, so that the files do not depend on the machine that writes them. CI runs it with `--check`, which fails when either file differs from what the script writes, so a class change is merged with its data dictionary. Only `REFERENCES` and `GROUPS` are specific to a module; the rest of the script is the same in every module repository (arras-energy/arras-tape#2, from arras-energy/arras-module-template#1). |

### 10. The `tape` module

Inside this group, numbers of other groups (1.3, 1.4, 1.15, 2.14, 8.1, 8.6, 9.2) and "open question 6" are `arras` decisions and questions, as they were when the group was written.

| # | Decision |
|---|---|
| 10.1 | The package reproduces gridlabd's `module/tape` and, inside it, the file operations of the separate `module/tape_file` (the `file` tape mode): the classes `player`, `shaper`, `recorder`, `multi_recorder`, `collector`, `histogram`, `group_recorder`, `violation_recorder`, `metrics_collector`, `metrics_collector_writer`, and `multiplayer` in registration order, with the published property names, types, units, keywords (in reverse publication order, 8.1), defaults (including the values the `create()` functions set, as 8.1 does), flags, descriptions, pass configurations, and readiness levels of `tape.cpp` and the class files; and the globals `tape::gnuplot_path`, `flush_interval`, `csv_data_only`, `csv_header_type` (one value shared with `csv_data_only`, as in gridlabd), `csv_keep_clean`, and `delta_mode_needed`. One module per class, with private helpers: `_common.py` (messages, state, C formats including `%a`, local time, property values as `gl_get_value()`/`gl_set_value()` handle them), `_file.py` (`tape_file.cpp`), `_aggregate.py` (the core's `aggregate.cpp`), `_json.py` (jsoncpp's `StyledWriter`), and `_base.py` (registration). (Edited 2026-11-28, arras-energy/arras#91: the C formats, local time, unit conversion, and property values moved to `arras._core`, `arras` decision 1.16; `_common.py` imports them, 1.8 here.) |
| 10.2 | Where gridlabd's documentation is incomplete or describes older code, the package follows the code (as 9.2 does). Where the documentation describes what the code computes but then defeats, the package follows the documentation (1.3) and lists the difference (1.4): player values in a header unit are converted (`docs/Module/Tape/Player.md`), recorded `double` values in another unit are converted (gridlabd's `convert_from_double()` converts but writes the unconverted number), and file headers follow `header_units` (gridlabd computes `out_property` but never writes it). |
| 10.3 | Behavior is reproduced row for row where gridlabd's is intended: timestamps and values are formatted with gridlabd's formats, headers and footers are gridlabd's, and the year-long `test_player_header` autotest gives gridlabd's output line for line. Behavior that only follows from how gridlabd's code is written is fixed in `arras` (10.4). (Edited 2026-11-24, #53: the quirks kept at first are now fixed.) |
| 10.4 | These gridlabd defects and quirks are fixed in `arras` only, not in gridlabd (2026-11-24), and listed under Differences from gridlabd (1.4) in each class's module: group recorder rows hold every value (gridlabd's `snprintf(... sizeof(line_buffer) ...)` uses the size of a pointer and ends the row after a truncated first value), `interval -1` writes changed rows (gridlabd's commit writes none), and a positive `flush_interval` flushes; the violation recorder checks and counts every object (its lists drop the second object, its unique lists the second name); metrics energies use the interval length (gridlabd multiplies by the flag `interval_write`); a direct shaper asks to run again at the next hour (gridlabd returns 0, a run error), and shape months are 1 to 12 and days 1 to 31 (gridlabd indexes its arrays with the file's numbers from 0); unit conversions of multi-recorders, multiplayers, and recorder output formats include the unit offset (gridlabd multiplies by the conversion of 1, so 0 degF is 0 degC); recorders, multi-recorders, and collectors write exactly `limit` rows (gridlabd `limit`+1), write the last sample of a positive interval when the run ends (gridlabd loses it), and a recorder with `interval 0` writes at the first time; a collector samples from the first time, so its first row is its first sample and its trigger works (gridlabd reads the interval only when the file opens); files still open when the run ends get their end lines (gridlabd leaves collector, multi-recorder, histogram, and group recorder files to the process exit); a multi-recorder's multi-run file is replaced at the end of the run and `line_units ALL` writes units; histogram rows have no trailing comma and `A..B` is a bin (C's `strtod()` reads `A.`); and a looping player skips its CSV header. |
| 10.5 | Where gridlabd's behavior is undefined, the package defines it and lists it (1.4): shaper day 31 has no shape, a triplex line without a conductor uses its configuration's rating, multiplayer values that cannot be read are not written, and aggregates that divide by zero are `nan` or an infinity. |
| 10.6 | Object error messages are written as `gl_error()` writes them and end the run with `RUNERR` without stopping it (`Runner.setexitcode()`, 2.14), as gridlabd's `output_error()` does; the `_err` autotests rely on it. Handlers return `TS_INVALID`, 0, or `False` only where the C++ code returns them. |
| 10.7 | Not modeled: the `memory` and `plot` tape modes (other modes fail as gridlabd fails when it cannot find `tape_MODE`), deltamode (objects with the `DELTAMODE` flag behave as objects without it; the module's deltamode functions are not modeled), the module's `check()` function, and plots. Times that gridlabd takes from the process's time zone (shaper hours, `strftime_format`) use the model's time zone; the `FULL` header's date, user, and host come from the process, as in gridlabd. |
| 10.8 | Classes that the violation recorder and metrics collectors read (powerflow, residential) are found by class name and read by property name, so they may come from gridlabd JSON or GLM stand-ins; group expressions use the find-language subset `arras._find` (1.15, formerly `assert._find`, 8.6; open question 6). (Edited 2026-11-28.) |
| 10.9 | The tests port every gridlabd autotest in `module/tape/autotest/` except the two deltamode tests, to `src/tape/_test/data/`, with the changes listed in `src/tape/_test/data/README.md` (GLM stand-ins for powerflow and residential classes, IANA time zones, `randomvar` refreshes replaced by a seeded Python handler, one-week runs for the random tests). gridlabd's own outputs in the autotest folder (`test_player_header_output.csv`, `test_multiplayer_record_*.csv`) are compared line for line. Without a gridlabd build in the session, the published properties were checked against the C++ source, not against `gridlabd --modhelp tape`. (Edited 2026-11-28: that check is a script, 1.6 here.) |

## Conventions inherited

From `arras` ([DESIGN.md](https://github.com/arras-energy/arras/blob/main/DESIGN.md),
"Conventions inherited"), and through it the Eudoxys package guidelines
([eudoxys/claude](https://github.com/eudoxys/claude), `skills/eudoxys-package`):

- `src/` layout with the tests in `src/tape/_test/` and their data in
  `src/tape/_test/data/`, each with a README (`arras` decision 1.11);
- one module per class with one public class; private helpers start
  with `_`;
- behavior from class event handlers `python:tape.EVENT` (`arras`
  decisions 1.13, 2.6); messages through `Runner.current()`;
- exceptions derived from `arras.exceptions.ArrasException`
  (`TapeError`), arguments checked early;
- "Differences from gridlabd" numbered in each module docstring with the
  reference commit (`arras` decision 1.4);
- pinned runner and Python in CI; pylint informational; coverage
  informational;
- one concern per PR, each PR referencing an approved issue
  (`CONTRIBUTING.md`); every issue assigned (`assign-issues.yaml`).

Departures from the Eudoxys guidelines, as in `arras`: the `src/` layout,
the documentation at `arras-energy.github.io` rather than `eudoxys.com`,
and no `"eudoxys"` keyword (not a Eudoxys package; not installed with
`epm`).

## Module layout

```
src/tape/          gridlabd tape module with tape_file (group 10), entry point tape:load
  __init__.py      package docs; load(model), classes(), init/precommit/presync/sync/postsync/commit/finalize(name,t)
  player.py        Player: class player
  shaper.py        Shaper: class shaper
  recorder.py      Recorder: class recorder; multi-run files, triggers, timestamps
  multi_recorder.py MultiRecorder: class multi_recorder
  collector.py     Collector: class collector
  histogram.py     Histogram: class histogram
  group_recorder.py GroupRecorder: class group_recorder
  violation_recorder.py ViolationRecorder: class violation_recorder
  metrics_collector.py MetricsCollector: class metrics_collector
  metrics_collector_writer.py MetricsCollectorWriter: class metrics_collector_writer
  multiplayer.py   Multiplayer: class multiplayer
  _base.py         TapeClass: registration shared by the classes
  _common.py       messages, object headers, per-object state; re-exports arras._core (1.8)
  _file.py         file tapes (gridlabd tape_file): headers, rows, CSV options
  _aggregate.py    Aggregate: collector aggregates (gridlabd aggregate.cpp)
  _json.py         jsoncpp StyledWriter text
  _test/           pytest tests; tape_test_random.py (randomvar stand-in)
    data/          gridlabd tape autotests ported to arras; their data and outputs
  _validate/       class definitions compared with gridlabd's source (1.6)
    data/          classes extracted from gridlabd's source
```

Dependencies on `arras`:

```mermaid
graph LR
  tape --> arras.model
  tape --> arras.module
  tape --> arras.oclass
  tape --> arras.runner
  tape --> arras._find
  tape --> arras._core
```

## Contracts

| function | called by | does |
|---|---|---|
| `load(model)` | `arras.model.Model.load_module("tape")` (entry point) | loads the module in `Module.registry`; registers the eleven classes (once per process); creates the `tape::` globals in the model |
| `init`, `precommit`, `presync`, `sync`, `postsync`, `commit`, `finalize` `(name, t)` | the class event handlers | the event of the object's class; raises `TapeError` outside a run or for an object of another module |
| `classes()` | users | the registered classes of module `tape`, in registration order |

## Dependencies

| need | status |
|---|---|
| `arras` | ✔ `arras-energy/arras` `main`, with `arras._find` (`arras` decision 1.15), `arras._core` (1.16), `Runner.setexitcode()` (2.14), and `Model.module_installer` (6.17) |
| `arras-assert` | test only: `test_player_buffer.glm` loads `module assert;` (1.3) |
| third-party packages | none |
| `gridlabd` install | not needed; the validation reads gridlabd's source through the committed extract (1.6) |

## Known issues to handle

- `arras` does not refresh `randomvar` properties, so the autotests that
  record them use a seeded Python handler (10.9).
- The GLM clock block does not read `timestamp` and object names may not
  contain spaces in `arras`; the ported autotests are changed for the
  first (`src/tape/_test/data/README.md`).
- A `complex_format` with fewer conversions than a complex value has parts
  is refused; gridlabd prints the leading parts (#1 here, moved from
  arras-energy/arras#75).
- The package imports the private `arras._find` and `arras._core`; a
  change to either in `arras` can break this package, and `arras`'s CI
  runs only the other module packages' tests that load `module tape;`.
  This repository's CI tests `arras` `main` after the merge.

## Open questions

1. The tape defects and quirks fixed in `arras` (10.4) stay in gridlabd
   by decision (2026-11-24), so gridlabd and `arras` give different files
   for those cases. Should gridlabd's tape documentation be completed to
   describe the `arras` behavior? (Was `arras` open question 9.)
2. Should `arras._find` and `arras._core` become public (`arras` open
   question 6), so that this package does not import private modules of
   `arras`?
