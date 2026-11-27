"""Replay complete gap, value-class and grade-extension evidence.

Exact source inputs and accepted coefficient witnesses live in assets.
Every contact kernel is saturated; enumeration limits fail closed.
No finite check establishes an all-H1 estimate.
"""
from pathlib import Path
import json
from common import require
import gap_selection, value_classes, grade_classes, saturated_images
ASSETS=Path(__file__).resolve().parent.parent/'assets'

def normalized(data):
    if isinstance(data,dict):
        return {k:normalized(v) for k,v in data.items() if k!='nodes'}
    if isinstance(data,(tuple,list)):
        return [normalized(v) for v in data]
    return data

def retained(name,actual):
    expected=json.loads((ASSETS/(name+'.json')).read_text())
    require(normalized(actual)==normalized(expected), 'recomputed '+name+' witnesses and exact certificates')

def run():
    gaps=gap_selection.run()
    retained('gap_selection',gaps)
    retained('value_classes',value_classes.run(gaps['two_anchor']))
    retained('grade_classes',grade_classes.run())
    saturated_images.run()
