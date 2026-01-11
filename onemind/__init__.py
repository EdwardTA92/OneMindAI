"""
OneMind Architecture v0.1

A modular, biology-faithful intelligence architecture built from local,
subjective state spaces that self-organize into emergent intelligence.
"""

__version__ = "0.1.0"

from onemind.core.types import BoundaryLabel, TracePacket
from onemind.core.invariants import LOCALITY_LAW, SYSTEM_INVARIANTS

__all__ = [
    "BoundaryLabel",
    "TracePacket",
    "LOCALITY_LAW",
    "SYSTEM_INVARIANTS",
]
