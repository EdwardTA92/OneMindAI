"""
OneMind Operator (Self/Brain) module.

Cognitive closure and executive function: language, planning, causal inference,
and motor orchestration.
"""

from onemind.operator.operator import Operator
from onemind.operator.planning import PlanningSystem
from onemind.operator.causal import CausalReasoning
from onemind.operator.language import LanguageSystem
from onemind.operator.motor_cortex import MotorCortex
from onemind.operator.reflection import ReflectiveLoop

__all__ = [
    "Operator",
    "PlanningSystem",
    "CausalReasoning",
    "LanguageSystem",
    "MotorCortex",
    "ReflectiveLoop",
]
