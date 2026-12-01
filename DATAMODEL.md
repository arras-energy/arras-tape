# `tape` data model

Classes of the `tape` module and their published properties, generated from `DATAMODEL.json` by `.github/datamodel.py`; don't edit this file, run `python3 .github/datamodel.py` instead.

Members are `type name [unit]`; an `object` property shows the class it refers to as `object~class~` when it refers to one class. Solid arrows are published inheritance (gridlabd `PT_INHERIT`): the class has its parent's properties. Dotted arrows are `object` properties that refer to another class of the module shown in the same diagram, labeled with the names of those properties. A parent class shown without members is drawn in full in another diagram. `DATAMODEL.json` has the keywords, flags, defaults, and descriptions.

## Overview

All the classes, with inheritance and references, without their members.

```mermaid
classDiagram
    direction LR
    class player
    class shaper
    class recorder
    class multi_recorder
    class collector
    class histogram
    class group_recorder
    class violation_recorder
    class metrics_collector
    class metrics_collector_writer
    class multiplayer
```

## Classes

The classes with their published properties.

```mermaid
classDiagram
    direction LR
    class player {
        char256 property
        char1024 file
        char8 filetype
        char32 mode
        int32 loop
    }
    class shaper {
        char1024 file
        char8 filetype
        char32 mode
        char256 group
        char256 property
        double magnitude
        double events
    }
    class recorder {
        char32 trigger
        char1024 file
        char8 filetype
        char32 mode
        char1024 multifile
        int32 limit
        char1024 plotcommands
        char32 xdata
        char32 columns
        int32 flush
        bool format
        double interval [s]
        char256 strftime_format
        method property
        enumeration output
        enumeration header_units
        enumeration line_units
    }
    class multi_recorder {
        double interval [s]
        method property
        char32 trigger
        char1024 file
        char8 filetype
        char32 mode
        char1024 multifile
        int32 limit
        char1024 plotcommands
        char32 xdata
        char32 columns
        char32 format
        enumeration output
        enumeration header_units
        enumeration line_units
    }
    class collector {
        char32 trigger
        char1024 file
        int32 limit
        char256 group
        int32 flush
        double interval [s]
        method property
    }
    class histogram {
        char1024 filename
        char8 filetype
        char32 mode
        char1024 group
        char1024 bins
        char256 property
        double min
        double max
        double samplerate [s]
        double countrate [s]
        int32 bin_count
        int32 limit
    }
    class group_recorder {
        char1024 file
        char1024 group
        double interval [s]
        double flush_interval [s]
        bool strict
        bool print_units
        char256 property
        int32 limit
        bool format
        enumeration complex_part
    }
    class violation_recorder {
        char256 file
        char256 summary
        char256 virtual_substation
        double interval [s]
        double flush_interval [s]
        bool strict
        bool echo
        int32 limit
        int32 violation_delay
        double xfrmr_thermal_limit_upper
        double xfrmr_thermal_limit_lower
        double line_thermal_limit_upper
        double line_thermal_limit_lower
        double node_instantaneous_voltage_limit_upper
        double node_instantaneous_voltage_limit_lower
        double node_continuous_voltage_limit_upper
        double node_continuous_voltage_limit_lower
        double node_continuous_voltage_interval
        double secondary_dist_voltage_rise_upper_limit
        double secondary_dist_voltage_rise_lower_limit
        double substation_breaker_A_limit
        double substation_breaker_B_limit
        double substation_breaker_C_limit
        double substation_pf_lower_limit
        double inverter_v_chng_per_interval_upper_bound
        double inverter_v_chng_per_interval_lower_bound
        double inverter_v_chng_interval
        set violation_flag
    }
    class metrics_collector {
        double interval [s]
    }
    class metrics_collector_writer {
        char1024 filename
        double interval [s]
    }
    class multiplayer {
        enumeration status
        char32 indexname
        enumeration on_error
        method file
        method property
    }
```
