"""
OneMindSystem - main system integration.

Coordinates all components into a unified organism.
"""

from typing import Dict, Any, Optional
import asyncio

from onemind.ssc.event_bus import SSCEventBus
from onemind.soma.soma import Soma
from onemind.operator.operator import Operator
from onemind.manifold.manifold import Manifold
from onemind.voice.voice import VoiceSubsystem
from onemind.field.field import Field
from onemind.orchestration.loops import SystemLoops


class OneMindSystem:
    """
    OneMind System - the complete organism.

    Integrates:
    - SSC Event Bus
    - Soma (Body)
    - Operator (Self/Brain)
    - Manifold (Memory)
    - Voice (Communication)
    - Field (Socialization)

    The system implements four main loops:
    1. Perception loop: World → Soma → Operator
    2. Action loop: Operator → Soma → World
    3. Memory loop: Events → Manifold → Retrieval
    4. Social loop: Manifold → Field → Propagation
    """

    def __init__(self):
        """
        Initialize the OneMind system.
        """
        # Core components
        self.event_bus = SSCEventBus()
        self.soma = Soma()
        self.operator = Operator()
        self.manifold = Manifold()
        self.voice = VoiceSubsystem()
        self.field = Field()

        # System loops
        self.loops = SystemLoops(
            soma=self.soma,
            operator=self.operator,
            manifold=self.manifold,
            field=self.field,
        )

        self.is_running: bool = False

    async def start(self) -> None:
        """
        Start the OneMind system.
        """
        print("Starting OneMind system...")

        # Start all components
        await self.event_bus.start()
        await self.soma.start()
        await self.operator.start()
        await self.manifold.start()
        await self.voice.start()
        await self.field.start()

        # Start system loops
        await self.loops.start()

        self.is_running = True
        print("OneMind system online.")

    async def stop(self) -> None:
        """
        Stop the OneMind system.
        """
        print("Stopping OneMind system...")

        self.is_running = False

        # Stop system loops
        await self.loops.stop()

        # Stop all components
        await self.field.stop()
        await self.voice.stop()
        await self.manifold.stop()
        await self.operator.stop()
        await self.soma.stop()
        await self.event_bus.stop()

        print("OneMind system offline.")

    async def process_input(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process input through the system.

        This demonstrates the complete flow:
        1. Input → Soma (transduction + labeling)
        2. Soma → Operator (compressed deltas)
        3. Operator → planning + reasoning
        4. Operator → Soma (motor programs)
        5. Soma → actuation
        6. Events → Manifold (memory)

        Args:
            input_data: Input to process

        Returns:
            System response
        """
        # 1. Transduce input via Soma
        sensed_data = await self.soma.sense(
            sensor_stream=input_data.get("stream", "default"),
            scope=input_data.get("scope", {})
        )

        # 2. Get coherence delta for Operator
        coherence_delta = await self.soma.get_coherence_delta()

        # 3. Operator perceives
        await self.operator.perceive(coherence_delta)

        # 4. Operator plans (if goal present)
        if "goal" in input_data:
            plan = await self.operator.plan(
                goal=input_data["goal"],
                constraints=input_data.get("constraints", {})
            )

            # 5. Execute plan via Soma
            execution_result = await self.operator.execute_plan(plan)

            return {
                "status": "success",
                "sensed_data": sensed_data,
                "plan": plan,
                "execution": execution_result,
            }

        return {
            "status": "success",
            "sensed_data": sensed_data,
        }

    def get_system_status(self) -> Dict[str, Any]:
        """
        Get system status report.

        Returns:
            Status of all components
        """
        return {
            "is_running": self.is_running,
            "soma": {
                "is_awake": self.soma.is_awake,
                "is_running": self.soma.is_running,
            },
            "operator": {
                "is_running": self.operator.is_running,
                "current_goal": self.operator.current_goal,
            },
            "manifold": {
                "is_running": self.manifold.is_running,
            },
            "voice": {
                "is_running": self.voice.is_running,
                "is_speaking": self.voice.is_speaking,
            },
            "field": {
                "is_running": self.field.is_running,
            },
            "event_bus": self.event_bus.get_stats(),
        }
