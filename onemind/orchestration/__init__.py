"""
OneMind orchestration layer.

Integrates all components into a coherent system.
"""

from onemind.orchestration.system import OneMindSystem
from onemind.orchestration.loops import SystemLoops

__all__ = [
    "OneMindSystem",
    "SystemLoops",
]
