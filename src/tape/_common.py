# pylint: disable=line-too-long
"""@private Helpers shared by the tape classes

Runner access and messages (gridlabd `gl_error()`, `gl_warning()`, ...),
object headers, and the state that each object keeps between its event
handlers. The gridlabd core behavior that the classes also use (C `printf`
formats, local time as `gl_strtime()` and `gl_mktime()` write and read it,
unit conversion, and `Prop`, a property read and written as
`gl_get_value()` and `gl_set_value()` do it) is in `arras._core`
(`arras` decision 1.16) and imported here, so the classes import every
helper from this module.
"""

import re
import weakref
from typing import Any

# pylint: disable=unused-import
from arras._core import CoreError, TS_ZERO, TS_NEVER, TS_INVALID, OBJECT_FLAGS, \
    c_format, hexfloat, cprintf, scan_double, atof, atoi, strtok, \
    find_unit, convert, unit_scale, \
    timezone, strtime, mktime, localtime, to_timestamp, clock, \
    to_double, to_complex, angle, fmt, INTEGER_TYPES, DOUBLE_TYPES, COMPLEX_TYPES, Prop
# pylint: enable=unused-import

MODULE = "tape"
"""Module name"""

TS_INIT, TS_OPEN, TS_DONE, TS_ERROR = range(4)
"""Tape status (gridlabd `TAPESTATUS`)"""

TRL_UNKNOWN, TRL_PRINCIPLE, TRL_CONCEPT, TRL_PROOF, TRL_STANDALONE, TRL_INTEGRATED, \
    TRL_DEMONSTRATED, TRL_PROTOTYPE, TRL_QUALIFIED, TRL_PROVEN = range(10)
"""Technology readiness levels (gridlabd `TECHNOLOGYREADINESSLEVEL`)"""

OF_DELTAMODE = OBJECT_FLAGS["DELTAMODE"]
"""Object flag that asks for deltamode (gridlabd `OF_DELTAMODE`)"""

TapeError = CoreError
"""Tape module error: the `arras._core` error, so that the errors of `Prop`
and of the core conversions are tape errors too"""

#
# Runner access and messages
#
def runner():
    """Runner of the calling thread

    Exceptions
    ----------
    - `TapeError`: no simulation is running in the calling thread
    """
    from arras.runner import Runner # pylint: disable=import-outside-toplevel
    current = Runner.current()
    if current is None:
        raise TapeError("tape handlers run only during an arras.runner.Runner simulation")
    return current

def gl_error(message:str) -> None:
    """`gl_error()`: an error line; the run goes on but ends with exit
    code `RUNERR`, as gridlabd's `output_error()` sets it"""
    from arras import exitcodes # pylint: disable=import-outside-toplevel
    current = runner()
    current.error(message)
    current.setexitcode(exitcodes.RUNERR)

def gl_warning(message:str) -> None:
    """`gl_warning()`: a warning line"""
    runner().warning(message)

def gl_verbose(message:str) -> None:
    """`gl_verbose()`: a verbose line"""
    runner().verbose(message)

def gl_output(message:str) -> None:
    """`gl_output()`: an output line"""
    runner().output(message)

def object_flags(model:Any, name:str) -> int:
    """Flag bits of an object's `flags` header"""
    text = model.objects[name].get("flags")
    if text in (None, ""):
        return 0
    text = str(text).strip()
    if re.fullmatch(r"0[xX][0-9a-fA-F]+|\d+", text):
        return int(text, 0)
    bits = 0
    for key in text.split("|"):
        bits |= OBJECT_FLAGS.get(key.strip(), 0)
    return bits

def object_label(model:Any, name:str) -> str:
    """`obj->name` as C prints it with `obj->name?obj->name:"(unnamed)"`"""
    obj = model.objects[name]
    return "(unnamed)" if name == f"{obj.oclass.name}:{obj.id}" else name

def is_named(model:Any, name:str) -> bool:
    """`True` when the object has a `name` header (not `CLASS:ID`)"""
    obj = model.objects[name]
    return name != f"{obj.oclass.name}:{obj.id}"

def parent_of(model:Any, name:str) -> str|None:
    """Name of the object's parent, or `None`"""
    parent = model.objects[name].get("parent")
    return parent if parent else None

#
# Object state kept between handler calls
#
_STATE: "weakref.WeakKeyDictionary[Any,dict[str,Any]]" = weakref.WeakKeyDictionary()

def get_state(model:Any, name:str) -> Any:
    """State saved by `set_state()` for an object of a model, or `None`"""
    return _STATE.get(model, {}).get(name)

def set_state(model:Any, name:str, state:Any) -> None:
    """Save the state of an object of a model (dropped with the model)"""
    _STATE.setdefault(model, {})[name] = state

def all_states(model:Any) -> dict[str,Any]:
    """States of the objects of a model, keyed on object name"""
    return _STATE.get(model, {})
