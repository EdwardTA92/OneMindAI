"""
OneMind Soma - The Body.

Central coordination of all embodied functions: sensing, acting, regulating.
"""

from typing import Dict, Any, List, Optional
import asyncio

from onemind.core.types import BoundaryLabel, CoherenceDelta, MotorProgram
from onemind.soma.transduction import TransductionPipeline
from onemind.soma.actuation import ActuationPipeline
from onemind.soma.proprioception import ProprioceptionSystem
from onemind.soma.metabolism import MetabolismRegulator
from onemind.soma.boundary import BoundaryLabeler


class Soma:
    """
    The Body - embodied substrate for the OneMind system.

    Responsibilities:
    - Sensor transduction (eyes, ears, telemetry)
    - Motor actuation (hands, muscles, tools)
    - Proprioception and error feedback
    - Metabolic regulation (budgets, wake/sleep, safety)
    - Boundary labeling (ALL signals must be labeled)

    Soma is the ONLY component that directly interfaces with the physical world.
    """

    def __init__(self):
        """
        Initialize the Soma (Body).
        """
        # Subsystems
        self.transduction = TransductionPipeline()
        self.actuation = ActuationPipeline()
        self.proprioception = ProprioceptionSystem()
        self.metabolism = MetabolismRegulator()
        self.boundary_labeler = BoundaryLabeler()

        # State
        self.is_awake: bool = False
        self.is_running: bool = False

    async def start(self) -> None:
        """
        Start the Soma systems.
        """
        self.is_running = True
        await self.transduction.start()
        await self.actuation.start()
        await self.metabolism.start()
        self.is_awake = True

    async def stop(self) -> None:
        """
        Stop the Soma systems.
        """
        self.is_running = False
        await self.transduction.stop()
        await self.actuation.stop()
        await self.metabolism.stop()
        self.is_awake = False

    async def sense(self, sensor_stream: str, scope: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transduce raw sensory input and label with SENSED boundary.

        Args:
            sensor_stream: Name of the sensor stream (camera, microphone, etc.)
            scope: Configuration for the sensor stream

        Returns:
            Labeled sensory data
        """
        # Transduce raw input
        raw_data = await self.transduction.transduce(sensor_stream, scope)

        # Label with SENSED boundary
        labeled_data = self.boundary_labeler.label(
            data=raw_data,
            boundary_label=BoundaryLabel.SENSED,
            source="transduction"
        )

        return labeled_data

    async def infer_features(self, sensed_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract features from sensed data and label with INFERRED boundary.

        Args:
            sensed_data: Raw sensed data

        Returns:
            Labeled inferred features
        """
        # Extract features
        features = await self.transduction.extract_features(sensed_data)

        # Label with INFERRED boundary
        labeled_features = self.boundary_labeler.label(
            data=features,
            boundary_label=BoundaryLabel.INFERRED,
            source="feature_extraction"
        )

        return labeled_features

    async def execute_motor_program(self, motor_program: MotorProgram) -> Dict[str, Any]:
        """
        Execute a motor program from the Operator.

        Args:
            motor_program: High-level motor program to execute

        Returns:
            Execution result with proprioceptive feedback
        """
        # Execute the motor program
        result = await self.actuation.execute_program(motor_program)

        # Label actions with ACTUATED boundary
        labeled_result = self.boundary_labeler.label(
            data=result,
            boundary_label=BoundaryLabel.ACTUATED,
            source="actuation"
        )

        # Collect proprioceptive feedback
        feedback = await self.proprioception.collect_feedback(labeled_result)

        return {
            "result": labeled_result,
            "proprioception": feedback,
        }

    async def get_coherence_delta(self) -> CoherenceDelta:
        """
        Generate coherence delta for Operator (respects Locality Law).

        Returns compressed summary of lower-level activity, NOT raw granular access.

        Returns:
            CoherenceDelta for Operator consumption
        """
        # Compute coherence metrics
        coherence_score = self._compute_coherence()
        stability_score = self._compute_stability()

        # Get salience-ranked event summaries
        salient_events = await self._get_salient_events()

        # Generate field-like activity summary
        activity_summary = self._summarize_activity()

        delta = CoherenceDelta(
            coherence_score=coherence_score,
            stability_score=stability_score,
            salient_events=salient_events,
            activity_summary=activity_summary,
            source_layer="Soma"
        )

        return delta

    async def apply_modulation(self, modulation: Dict[str, Any]) -> None:
        """
        Apply modulation from Operator (downward influence as bias/thresholds).

        Operator does NOT directly control Soma internals; it modulates via
        budgets, priorities, and thresholds.

        Args:
            modulation: Modulation parameters from Operator
        """
        # Update budgets
        if "budgets" in modulation:
            await self.metabolism.update_budgets(modulation["budgets"])

        # Update priorities
        if "priorities" in modulation:
            await self.transduction.update_priorities(modulation["priorities"])

        # Update thresholds
        if "thresholds" in modulation:
            await self.actuation.update_thresholds(modulation["thresholds"])

    def _compute_coherence(self) -> float:
        """
        Compute internal coherence score.

        Returns:
            Coherence score [0.0, 1.0]
        """
        # TODO: Implement coherence computation across subsystems
        return 0.75

    def _compute_stability(self) -> float:
        """
        Compute stability score.

        Returns:
            Stability score [0.0, 1.0]
        """
        # TODO: Implement stability computation
        return 0.80

    async def _get_salient_events(self) -> List[Dict[str, Any]]:
        """
        Get salience-ranked event summaries.

        Returns:
            List of salient events (compressed summaries only)
        """
        # TODO: Implement salience ranking
        return []

    def _summarize_activity(self) -> Dict[str, Any]:
        """
        Generate field-like summary of lower-level activity.

        Returns:
            Aggregated activity summary
        """
        # TODO: Implement activity aggregation
        return {
            "transduction_load": 0.0,
            "actuation_load": 0.0,
            "error_count": 0,
        }
