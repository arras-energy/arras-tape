# MANIFEST

Map of the `arras-energy/arras-tape` repository. Every tracked file is
covered by one row or glob below; check with
`python3 .github/check_manifest.py`. Update this file in the same PR that
adds, moves, or deletes a file.

## Start here

1. `CLAUDE.md` — conventions and working rules
2. `DESIGN.md` — decisions (group 10 keeps its `arras` numbers)
3. `src/tape/__init__.py` — package docs, `load()`, the event handlers
4. `src/tape/recorder.py` — the `recorder` class, the most used one
5. `src/tape/_common.py` — shared helpers, and what comes from `arras._core`

## Task index

- Change a class's properties: the class module (`src/tape/<class>.py`, `PROPERTIES`), its docstring, `src/tape/_test/test_tape_module.py` (`test_classes`), then run `src/tape/_validate/validate_classes.py` and update `_validate/README.md` and `_test/test_validate_classes.py`
- Change what a player or recorder writes or reads: the class module, `src/tape/_file.py` (file tapes, headers, CSV options), its Differences from gridlabd, `DESIGN.md` 10.3/10.4, tests in `src/tape/_test/test_tape_players.py` or `test_tape_recorders.py`
- Change collector aggregates: `src/tape/_aggregate.py`, `src/tape/collector.py`, `src/tape/_test/test_tape_recorders.py`
- Change a C format, unit conversion, local time, or property value (`Prop`): `arras._core` in `arras-energy/arras` (decision 1.8)
- Change group expressions: `arras._find` in `arras-energy/arras` (decision 10.8)
- Port or change an autotest: `src/tape/_test/data/` and its `README.md`; `src/tape/_test/test_tape_autotest.py`
- Re-extract the gridlabd classes: `src/tape/_validate/extract_classes.py` on a gridlabd checkout; `src/tape/_validate/README.md`
- Update docs: the docstrings (pdoc), `README.md` (its examples are doctests)
- Update the data dictionary after a class, property, or global changes: `python3 .github/datamodel.py` (writes `DATAMODEL.json` and `DATAMODEL.md`; `REFERENCES` in it names the classes each `object` property refers to, `GROUPS` splits the class diagram)
- Release: `pyproject.toml` version; see the eudoxys-package checklist

## Package

| Path | Purpose | Notes |
|---|---|---|
| `src/tape/__init__.py` | package docs, `load()`, `classes()`, the event handlers | pdoc landing page; entry point `tape:load`; tested by `_test/test_tape_module.py` |
| `src/tape/player.py` | `Player`: class `player` | tested by `_test/test_tape_players.py` |
| `src/tape/shaper.py` | `Shaper`: class `shaper` | tested by `_test/test_tape_players.py` |
| `src/tape/multiplayer.py` | `Multiplayer`: class `multiplayer` | tested by `_test/test_tape_players.py`, `test_tape_autotest.py` |
| `src/tape/recorder.py` | `Recorder`: class `recorder` | tested by `_test/test_tape_recorders.py` |
| `src/tape/multi_recorder.py` | `MultiRecorder`: class `multi_recorder` | tested by `_test/test_tape_recorders.py` |
| `src/tape/collector.py` | `Collector`: class `collector` | tested by `_test/test_tape_recorders.py` |
| `src/tape/histogram.py` | `Histogram`: class `histogram` | tested by `_test/test_tape_recorders.py`, `test_tape_autotest.py` |
| `src/tape/group_recorder.py` | `GroupRecorder`: class `group_recorder` | tested by `_test/test_tape_recorders.py` |
| `src/tape/violation_recorder.py` | `ViolationRecorder`: class `violation_recorder` | tested by `_test/test_tape_powerflow.py` |
| `src/tape/metrics_collector.py` | `MetricsCollector`: class `metrics_collector` | tested by `_test/test_tape_powerflow.py` |
| `src/tape/metrics_collector_writer.py` | `MetricsCollectorWriter`: class `metrics_collector_writer` | tested by `_test/test_tape_powerflow.py` |
| `src/tape/_base.py` | `TapeClass`: registration shared by the classes | private |
| `src/tape/_common.py` | messages, object headers, per-object state; re-exports `arras._core` | private; tested by `_test/test_tape_module.py` |
| `src/tape/_file.py` | file tapes (gridlabd `tape_file`) | private |
| `src/tape/_aggregate.py` | `Aggregate`: collector aggregates (gridlabd `aggregate.cpp`) | private |
| `src/tape/_json.py` | jsoncpp `StyledWriter` text | private; for `metrics_collector_writer` |

## Tests and validation

| Path | Purpose | Notes |
|---|---|---|
| `src/tape/_test/README.md` | how to run the tests, what each checks | |
| `src/tape/_test/conftest.py` | registry reset, temporary folder, `helpers` fixture | |
| `src/tape/_test/test_*.py` | tests | fast, no network |
| `src/tape/_test/tape_test_random.py` | `randomvar` stand-in handler of the ported autotests | not a test |
| `src/tape/_test/data/README.md` | provenance of the ported autotests and their changes | |
| `src/tape/_test/data/test_*.glm` | gridlabd autotests ported to `arras` | curated; `*_err.glm` must fail |
| `src/tape/_test/data/test_recorder_flush_sync.py` | commit handler of the `test_recorder_flush_*` autotests | curated; not a test (collection ignores `data/`) |
| `src/tape/_test/data/powerflow.glm` | GLM stand-ins for powerflow classes | included by autotests |
| `src/tape/_test/data/residential.glm` | GLM stand-ins for residential classes | included by autotests |
| `src/tape/_test/data/water_and_setpoint_schedule_v3.glm` | schedules of `test_player_header.glm` | curated; 0.1 MB |
| `src/tape/_test/data/*.player` | player input files of the autotests | curated |
| `src/tape/_test/data/test_multiplayer.csv` | multiplayer input | curated |
| `src/tape/_test/data/test_player_header.csv` | player input with a header | curated; 0.6 MB; use `head` |
| `src/tape/_test/data/test_player_header_output.csv` | output gridlabd wrote for `test_player_header.glm` | gridlabd-written; 0.8 MB; use `head` |
| `src/tape/_test/data/test_multiplayer_record_*.csv` | outputs gridlabd wrote for `test_multiplayer.glm` | gridlabd-written |
| `src/tape/_validate/README.md` | class validation: inputs, procedure, results | |
| `src/tape/_validate/extract_classes.py` | extracts the published classes from gridlabd's C++ source | run by hand; tested by `_test/test_validate_classes.py` |
| `src/tape/_validate/validate_classes.py` | compares the classes with the extract | run by hand and by `_test/test_validate_classes.py` |
| `src/tape/_validate/data/gridlabd_classes.json` | classes extracted from gridlabd 076e78a | generated by `extract_classes.py`; 24 kB |

## Repository

| Path | Purpose | Notes |
|---|---|---|
| `README.md` | user overview, installation, example | examples are doctests |
| `CLAUDE.md` | assistant guidance | |
| `DESIGN.md` | package design and decisions | |
| `MANIFEST.md` | this file | |
| `DATAMODEL.json` | data dictionary: globals, classes, published properties, `object` references | generated by `.github/datamodel.py`; use `jq` when large |
| `DATAMODEL.md` | Mermaid class diagrams of the data dictionary | generated by `.github/datamodel.py` |
| `CONTRIBUTING.md` | contributor guide | approved-issue rule |
| `TODO.md` | roadmap | |
| `pyproject.toml` | packaging, entry point, pytest and coverage settings | version here |
| `requirements.txt` | dependencies (`arras` from GitHub) | |
| `Makefile` | `make docs`, `make test`, `make manifest`, `make datamodel` | |
| `conftest.py` | turns `arras` module installs off in tests | |
| `LICENSE` | MIT | |
| `.gitignore` | | |
| `.gitattributes` | | |
| `.github/workflows/validate.yaml` | CI: manifest, data model, pylint, tests, coverage | also weekly; installs `arras-assert` for one autotest |
| `.github/workflows/deploy-pages.yml` | docs and coverage report to GitHub Pages | after Validation on `main` |
| `.github/workflows/approved-issue.yaml` | closes new contributors' PRs without an approved issue | `workflow_run` after the trigger below; runs from `main` |
| `.github/workflows/approved-issue-trigger.yaml` | starts the approved-issue check for each opened, reopened, or edited PR | `pull_request`, read-only, runs no PR code |
| `.github/workflows/assign-issues.yaml` | assigns unassigned issues | |
| `.github/check_manifest.py` | checks this file | |
| `.github/datamodel.py` | writes `DATAMODEL.json` and `DATAMODEL.md` from the registered classes; `--check` reports them out of date | run by hand and by CI (`--check`); only `REFERENCES` and `GROUPS` are module-specific |

## Don't read

`docs/` (generated), `htmlcov/`, `.venv/`, `*.egg-info/`, `src/tape/_test/data/test_player_header*.csv` in full.
