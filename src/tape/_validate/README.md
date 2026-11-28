Validation
----------

## Classes

Are the classes that the package registers the classes that gridlabd's
`module/tape` publishes? The behavior is validated by the gridlabd
autotests ported to `../_test/data/`, two of which compare their output
with gridlabd's own output line for line (decision 10.9); this compares
the class definitions themselves.

Without a gridlabd build, the reference is gridlabd's C++ source rather
than `gridlabd --modhelp=json tape` (decision 10.9). `extract_classes.py`
reads the source and writes the classes it publishes to
`data/gridlabd_classes.json`; `validate_classes.py` compares that file with
the classes the package registers. Run them from the repository root, with
the package installed:

	python3 src/tape/_validate/extract_classes.py GRIDLABD_DIR COMMIT > src/tape/_validate/data/gridlabd_classes.json
	python3 src/tape/_validate/validate_classes.py [GRIDLABD_CLASSES_JSON]

`validate_classes.py` prints one line per difference and the number of
differences, which is also its exit code. `../_test/test_validate_classes.py`
runs it and checks that it finds only the differences recorded below, that
it reports a changed class definition, and that the extractor reads a
synthetic publish block correctly.

### Inputs

| Input | File | Basis |
| ----- | ---- | ----- |
| gridlabd classes | `data/gridlabd_classes.json` | extracted by `extract_classes.py` on 2026-11-28 from [arras-energy/gridlabd](https://github.com/arras-energy/gridlabd) `master` at 076e78a6c16b2fbe472a31854f87bfee6deae5a9 (2026-08-16, the reference version of `DESIGN.md`): `module/tape/tape.cpp`, `histogram.cpp`, `group_recorder.cpp`, `violation_recorder.cpp`, `metrics_collector.cpp`, `metrics_collector_writer.cpp`, `multiplayer.cpp`, with keyword values resolved from the `enum` and `#define` constants of `module/tape/*.h` and `*.cpp`. 11 classes, 109 properties; 24 kB. |
| arras classes | the installed `tape` package | `load()` into an empty `arras.model.Model` |

### Procedure

1. Extract (once per gridlabd version): for each class that `tape.cpp`'s
   `init()` registers, in registration order (the classes of `tape.cpp`,
   then `new_histogram()` ... `new multiplayer()`), take the pass
   configuration and `trl` of `gl_register_class()` or
   `gld_class::create()` (a class whose `trl` is not set keeps the 0 that
   `class_register()`'s `memset()` gives it), then the properties of each
   `gl_publish_variable()` call and `PUBLISH_STRUCT()` macro in source
   order: name, unit (`name[unit]` or `PT_UNITS`), type, flags
   (`PT_REQUIRED`, ...), keywords, `PT_DEFAULT`, and `PT_DESCRIPTION`.
   Comments and `#if 0` blocks are skipped. An unknown publish option
   stops the extraction.
2. Reset `arras.oclass.Class.registry` and load the module into an empty
   model (`Model.load_module("tape")`).
3. Compare the class order, and for each class its pass configuration,
   `trl`, and properties in order: type, unit, flags (except `CHARSET`,
   which `arras` sets for a set with single-character keywords), keywords
   (names and values, then their order, which is the reverse of
   publication, as gridlabd lists them, decision 10.1), the default where
   the source publishes one (numbers compared as numbers, so `-1 s`
   equals `-1`), and the description.

### Results

2026-11-28, `arras-tape` 0.0.0 with `arras` at the PR that moved the
package (arras-energy/arras#91): **0 differences**. Every class, pass
configuration, readiness level, property, flag, keyword, published
default, and description compared matches.

The defaults that the C++ `create()` functions set for each object (which
the package publishes as class defaults, decision 10.1) are not in the
publish calls and are not compared; `../_test/test_tape_module.py` checks
them against the source by hand.

### Known gaps

- The extractor reads the publish calls, not a running gridlabd, so it
  cannot see properties published at run time or defaults that `create()`
  sets; the classes of this module publish none at run time.
- The globals (`tape::gnuplot_path`, ...) are created with
  `gl_global_create()` and are not extracted; `../_test/test_tape_module.py`
  tests them.
- Re-extract when the gridlabd reference version changes, and update this
  README and the expected differences in the test.

## References

1. `arras-energy/gridlabd`: `module/tape/` (`tape.cpp` and the class
   files named above), `source/class.cpp` (`class_register()`),
   `source/gridlabd.h` (`PUBLISH_STRUCT()`).
