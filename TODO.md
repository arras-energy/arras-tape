# Package

- [x] Move the `tape` package from `arras` to its own distribution (see `DESIGN.md` group 1, arras-energy/arras#91)
- [x] Class validation against gridlabd's source (see `src/tape/_validate/`)
- [x] Data dictionary `DATAMODEL.json` and its Mermaid diagrams `DATAMODEL.md`, maintained by `.github/datamodel.py` (decision 1.9, #2)
- [ ] First release (`YEAR.MONTH.0`), after arras-energy/arras#91 is on `arras` `main`
- [ ] Create the `approved` and `priority: *` labels and enable GitHub Pages (source: GitHub Actions)

# Module

- [x] Classes `player`, `shaper`, `recorder`, `multi_recorder`, `collector`, `histogram`, `group_recorder`, `violation_recorder`, `metrics_collector`, `metrics_collector_writer`, `multiplayer` and the `tape::` globals (decision 10.1)
- [x] Every gridlabd autotest ported except the deltamode tests (decision 10.9)
- [ ] `complex_format` with fewer conversions than parts (issue #1)
- [ ] Use public `arras` find and core APIs when there are some (`DESIGN.md` open question 2)
- [ ] Deltamode, the `memory` and `plot` modes, if `arras` runs deltamode (decision 10.7)
