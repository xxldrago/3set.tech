"""Bind main-SUK matching to bundled dictionaries; no network or installation."""
from pathlib import Path
import sys


def engine():
    packages=Path(__file__).resolve().parents[1]/'vendor'/'packages'
    sys.path.insert(0,str(packages))
    from vendor.morphology import MorphologyEngine
    result=MorphologyEngine('ru')
    if result.backend.name!='pymorphy3':
        raise ValueError('bundled_russian_morphology_unavailable')
    return result
