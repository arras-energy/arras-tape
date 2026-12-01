[![Validation](https://github.com/arras-energy/arras-tape/actions/workflows/validate.yaml/badge.svg)](https://github.com/arras-energy/arras-tape/actions/workflows/validate.yaml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Farras-energy.github.io%2Farras-tape%2Fcoverage%2Fbadge.json)](https://arras-energy.github.io/arras-tape/coverage/)
[![Documentation](https://github.com/arras-energy/arras-tape/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/arras-energy/arras-tape/actions/workflows/deploy-pages.yml)

# arras-tape

The gridlabd `tape` module for [Arras Energy](https://www.arras.energy/), implemented in Python for the [`arras`](https://github.com/arras-energy/arras) engine. Its objects play values from files into a model (players, shapers, multiplayers) and record properties, aggregates, histograms, violations, and metrics to files (recorders and collectors) during an `arras` simulation. The package provides the classes `player`, `shaper`, `recorder`, `multi_recorder`, `collector`, `histogram`, `group_recorder`, `violation_recorder`, `metrics_collector`, `metrics_collector_writer`, and `multiplayer`, and the `tape::` globals, as gridlabd's `module/tape` publishes them, with the file operations of gridlabd's separate `tape_file` module. The `memory` and `plot` tape modes are not implemented.

## Documentation

See https://arras-energy.github.io/arras-tape for the classes, their properties and behavior, and the differences from gridlabd.

See https://arras-energy.github.io/arras for the `arras` engine, and https://docs.gridlabd.us/ for HiPAS GridLAB-D.

## Installation

`arras` installs this package itself the first time a model loads the module (`module tape;`) and no installed package provides it: it finds this repository, `arras-energy/arras-tape`, and installs it with `pip` into the running Python (see `arras.model.install_module()`). To install it ahead of time, for example on a computer without network access at run time:

```bash
pip install "arras-tape @ git+https://github.com/arras-energy/arras-tape"
```

The package needs Python 3.12 and `arras`, which `pip` installs from `arras-energy/arras` when it is not installed already. An installed `arras` is kept.

## Example

A model loads the module as gridlabd does, with `module tape;`. A recorder records properties of its parent; the file `-` writes to the run's output:

```python
>>> from arras import Model, Runner
>>> m = Model()
>>> m.read_glm("""
... clock { starttime "2020-01-01 00:00:00 UTC"; stoptime "2020-01-01 02:00:00 UTC"; }
... module tape { csv_header_type NAME; }
... class load { double power[kW]; }
... object load { power 1.5; object recorder { property "power[W]"; file "-"; interval 3600; }; }
... """)
>>> Runner(model=m).stdout
['timestamp,power[W]', '2020-01-01 00:00:00 UTC,+1500 W', '2020-01-01 01:00:00 UTC,+1500 W', '2020-01-01 02:00:00 UTC,+1500 W']
```

The classes are registered in gridlabd's order:

```python
>>> import tape
>>> [oclass.name for oclass in tape.classes()]
['player', 'shaper', 'recorder', 'multi_recorder', 'collector', 'histogram', 'group_recorder', 'violation_recorder', 'metrics_collector', 'metrics_collector_writer', 'multiplayer']
```

## Maintenance

```bash
python3.12 -m venv .venv && . .venv/bin/activate
pip install -e . pytest pytest-cov
pip install --no-deps "arras-assert @ git+https://github.com/arras-energy/arras-assert"
pytest --cov                                        # tests, with coverage
python3 src/tape/_validate/validate_classes.py      # classes against gridlabd's source
python3 .github/check_manifest.py                   # MANIFEST.md covers every file
python3 .github/datamodel.py                        # DATAMODEL.json and DATAMODEL.md from the classes
make docs                                           # documentation in docs/
```

One ported gridlabd autotest loads the `assert` module, so the tests need `arras-assert`; `--no-deps` keeps the installed `arras`. To test with an `arras` working copy rather than its `main`, install it first (`pip install -e ../arras`); `pip` keeps it. See `src/tape/_test/README.md` for what the tests check and `src/tape/_validate/README.md` for the validation. The coverage report for `main` is published at https://arras-energy.github.io/arras-tape/coverage/.

Contributors: see [CONTRIBUTING.md](CONTRIBUTING.md). The design and its decisions are in [DESIGN.md](DESIGN.md), a map of the files in [MANIFEST.md](MANIFEST.md), and the data dictionary of the classes in [DATAMODEL.json](DATAMODEL.json), with its Mermaid diagrams in [DATAMODEL.md](DATAMODEL.md).

## Source Code Repositories

See https://github.com/arras-energy for the project's repositories.
