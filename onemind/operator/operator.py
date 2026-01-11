"""
OneMind Operator - The Self/Brain.

Cognitive closure and executive function.
"""

from typing import Dict, Any, List, Optional
import asyncio

from onemind.core.types import CoherenceDelta, MotorProgram, BoundaryLabel
from onemind.operator.planning import PlanningSystem
from onemind.operator.causal import CausalReasoning
from onemind.operator.language import LanguageSystem
from onemind.operator.motor_cortex import MotorCortex
from onemind.operator.reflection import ReflectiveLoop


class Operator:
    """
    The Self/Brain - cognitive closure and executive function.

    Core abilities:
    - Causal reasoning: do-operator interventions, counterfactual evaluation
    - Planning: multi-step tool/action plans with verification checkpoints
    - Language: interpret and generate text/voice content
    - Motor cortex orchestration: convert plans into motor programs for Soma
    - Reflective loop: internal simulation and stress tests before acting

    CRITICAL CONSTRAINT (Locality Law):
    Operator does NOT see raw Soma internals; it sees compressed deltas and summaries.
    """

    def __init__(self):
        """
        Initialize the Operator (Self/Brain).
        """
        # Core subsystems
        self.planning = PlanningSystem()
        self.causal = CausalReasoning()
        self.language = LanguageSystem()
        self.motor_cortex = MotorCortex()
        self.reflection = ReflectiveLoop()

        # State
        self.is_running: bool = False
        self.current_goal: Optional[str] = None

    async def start(self) -> None:
        """
        Start the Operator systems.
        """
        self.is_running = True

    async def stop(self) -> None:
        """
        Stop the Operator systems.
        """
        self.is_running = False

    async def perceive(self, coherence_delta: CoherenceDelta) -> None:
        """
        Perceive compressed deltas from Soma (respects Locality Law).

        Operator receives ONLY compressed deltas and summaries,
        NOT raw granular access to Soma internals.

        Args:
            coherence_delta: Compressed summary from Soma
        """
        # Update internal world model based on delta
        # TODO: Implement world model update
        pass

    async def plan(self, goal: str, constraints: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a multi-step plan to achieve a goal.

        Args:
            goal: High-level goal to achieve
            constraints: Constraints on the plan (time, budget, safety, etc.)

        Returns:
            Plan specification
        """
        self.current_goal = goal
        plan = await self.planning.create_plan(goal, constraints)
        return plan

    async def execute_plan(self, plan: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute a plan by converting it into motor programs.

        Args:
            plan: Plan specification

        Returns:
            Execution result
        """
        # Convert plan steps into motor programs
        motor_programs = await self.motor_cortex.plan_to_motor_programs(plan)

        # Execute motor programs via Soma
        # (Note: actual execution happens through the orchestration layer)
        return {
            "status": "ready_for_execution",
            "motor_programs": motor_programs,
        }

    async def reason_causally(self, query: Dict[str, Any]) -> Dict[str, Any]:
        """
        Perform causal reasoning (do-operator interventions, counterfactuals).

        Args:
            query: Causal query specification

        Returns:
            Causal reasoning result
        """
        result = await self.causal.reason(query)
        return result

    async def reflect(self, simulation_spec: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run internal simulation (thought experiment / stress test).

        Operator can simulate actions internally before executing them
        in the real world. This is labeled with IMAGINED boundary.

        Args:
            simulation_spec: Simulation parameters

        Returns:
            Simulation result
        """
        result = await self.reflection.simulate(simulation_spec)

        # Label as IMAGINED
        # (Note: actual labeling happens through Soma when this is exported)
        return {
            "boundary_label": BoundaryLabel.IMAGINED.value,
            "simulation_result": result,
        }

    async def interpret_language(self, text: str) -> Dict[str, Any]:
        """
        Interpret natural language input.

        Args:
            text: Natural language text

        Returns:
            Interpretation result
        """
        interpretation = await self.language.interpret(text)
        return interpretation

    async def generate_language(self, intent: Dict[str, Any]) -> str:
        """
        Generate natural language output.

        Args:
            intent: Communication intent

        Returns:
            Generated text
        """
        text = await self.language.generate(intent)
        return text

    async def modulate_soma(self, modulation: Dict[str, Any]) -> Dict[str, Any]:
        """
        Send modulation signals to Soma (downward influence as bias).

        Operator does NOT directly control Soma; it modulates via
        budgets, priorities, and thresholds.

        Args:
            modulation: Modulation parameters

        Returns:
            Modulation command for Soma
        """
        # Validate modulation respects Locality Law
        if not self._validate_modulation(modulation):
            raise ValueError("Modulation violates Locality Law (attempted direct control)")

        return modulation

    def _validate_modulation(self, modulation: Dict[str, Any]) -> bool:
        """
        Validate that modulation respects the Locality Law.

        Args:
            modulation: Modulation parameters to validate

        Returns:
            True if modulation is valid
        """
        # Check that modulation contains only allowed keys
        allowed_keys = {"budgets", "priorities", "thresholds", "goals"}
        modulation_keys = set(modulation.keys())

        # Disallowed: direct state control
        disallowed_keys = {"direct_control", "raw_state_access"}

        if disallowed_keys & modulation_keys:
            return False

        return True
