# CLAUDE.md

Guidance for Claude when working in the `arras-energy/arras-tape`
repository. General package conventions are in the `eudoxys-package` skill
([eudoxys/claude](https://github.com/eudoxys/claude)) and in `arras`'s
`DESIGN.md`; this file records only what is specific to this package.

## What this is

The gridlabd `tape` module for the `arras` engine, as its own distribution
(`arras-tape`, top-level package `tape`, `arras.modules` entry point
`tape`). Python 3.12 only, alpha. Input: models that load `module tape;`
and the files their players read; output: the files (or run output, file
`-`) that recorders and collectors write, error and warning lines, and the
run's exit code in `arras.runner.Runner` simulations. `arras` installs this
package on demand when a model loads the module (`arras` decision 6.17).

- Docs site: https://arras-energy.github.io/arras-tape (pdoc from docstrings)
- Maintainer: David P. Chassin
- No CLI; the `arras` command runs models that use the module.

## Where things are

- `MANIFEST.md`: map of every file, a task index, and what not to read.
  Read it first instead of listing folders.
- `DESIGN.md`: numbered decisions. Group 10 keeps its `arras` numbers
  (10.1 to 10.9), so "decision 10.4" in code means the same here and in
  `arras`. Follow the decisions; ask before departing from one.

Depends only on `arras` (`arras-energy/arras`): `arras.model`,
`arras.module`, `arras.oclass`, `arras.runner`, and the private
`arras._find` (group expressions, `arras` decision 1.15) and `arras._core`
(C formats, units, local time, `Prop`; `arras` decision 1.16).

## Core conventions

- One module per class (`player.py`, `recorder.py`, ...), each with one
  public class whose `NAME` is the gridlabd class name; shared code in
  `_base.py`, `_common.py`, `_file.py`, `_aggregate.py`, `_json.py`.
- Class modules import helpers from `_common`, which re-exports
  `arras._core` (decision 1.8); don't import `arras._core` directly in a
  class module. A helper that `pypower`, `powerflow`, or `commercial` also
  need belongs in `arras._core`, through a PR in `arras` first.
- Behavior comes from the class event handlers `python:tape.EVENT`;
  per-object state is kept per model and object name
  (`_common.get_state()`), not in the model.
- Output reproduces gridlabd's formats and headers (decision 10.3); the
  gridlabd defects fixed here are listed in 10.4. A change in output is a
  difference from gridlabd: list it in the module docstring's numbered
  "Differences from gridlabd".
- Object errors are written with `gl_error()`, which ends the run with
  `RUNERR` without stopping it (decision 10.6). Errors raise `TapeError`
  (`arras._core.CoreError`, an `arras.exceptions.ArrasException`).

## Build, test, docs

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install --upgrade pip && pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert"
pytest --cov
python3 src/tape/_validate/validate_classes.py
python3 .github/check_manifest.py
make docs
```

`pip install -e .` installs `arras` from its `main` unless one is installed;
install an `arras` working copy first (`pip install -e ../arras`) to test
against it. `arras-assert` is needed because `test_player_buffer.glm`
loads `module assert;` (decision 1.3). Tests take about 15 seconds, need
no network, and turn `arras` module installs off (`conftest.py`). CI
installs non-editable and also runs weekly, because `arras` `main`
changes without a push here.

## Known rough edges (don't "fix" silently; mention or ask)

- The package imports the private `arras._find` and `arras._core`
  (DESIGN open question 2).
- The ported autotests declare stand-in classes for `powerflow` and
  `residential` in GLM (`_test/data/*.glm`) although `arras` has those
  modules; using them would make these tests depend on those packages.
- `complex_format` with fewer conversions than parts is refused (issue
  #1, from arras-energy/arras#75).
- `_validate/data/gridlabd_classes.json` is generated from gridlabd's
  source by `_validate/extract_classes.py`; regenerate it rather than
  editing it.

## Working rules

- Don't commit generated output (`docs/`, `htmlcov/`, `.coverage`, the
  files the tests write).
- `src/tape/_test/data/` is curated: ported gridlabd autotests and
  gridlabd's own outputs, with the changes listed in its README.
- When a class, property, or output changes: update the module docstring
  and its example output, the package docstring, the README, `DESIGN.md`,
  and, for class definitions, the expected differences in
  `_test/test_validate_classes.py` and `_validate/README.md`.
- Update `MANIFEST.md` when adding, moving, or deleting files.
- A change that needs a change in `arras` goes to `arras` first; this
  repository's CI uses `arras` `main`.
