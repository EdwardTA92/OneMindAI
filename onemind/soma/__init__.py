"""
OneMind Soma (Body) module.

The embodied substrate: transduction + actuation + regulation + boundary maintenance.
Soma is the ONLY component that directly interfaces with sensors and motor outputs.
"""

from onemind.soma.soma import Soma
from onemind.soma.transduction import TransductionPipeline
from onemind.soma.actuation import ActuationPipeline
from onemind.soma.proprioception import ProprioceptionSystem
from onemind.soma.metabolism import MetabolismRegulator
from onemind.soma.boundary import BoundaryLabeler

__all__ = [
    "Soma",
    "TransductionPipeline",
    "ActuationPipeline",
    "ProprioceptionSystem",
    "MetabolismRegulator",
    "BoundaryLabeler",
]
