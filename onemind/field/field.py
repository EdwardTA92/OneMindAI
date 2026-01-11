"""
OneMind Field - global commons for socialization.

Open coupling via MCP. No single tyrannical control point.
"""

from typing import Dict, Any, List, Optional
import asyncio

from onemind.field.propagation import PropagationEngine
from onemind.field.fitness import FitnessScoring
from onemind.field.safety import SafetyLayer


class Field:
    """
    Global read/write/sense commons for OneMind socialization.

    Properties:
    - Open coupling via MCP (read/write/sense)
    - No single tyrannical control point
    - Propagation governed by provenance + coherence fitness

    Safety/Anti-capture:
    - Sybil resistance (identity + reputation)
    - Rate limits and quarantine
    - Trust tiers
    - Provenance requirements
    """

    def __init__(self):
        """
        Initialize the Field.
        """
        self.propagation = PropagationEngine()
        self.fitness = FitnessScoring()
        self.safety = SafetyLayer()

        self.contributions: Dict[str, Dict[str, Any]] = {}
        self.is_running: bool = False

    async def start(self) -> None:
        """
        Start the Field systems.
        """
        self.is_running = True
        await self.propagation.start()

    async def stop(self) -> None:
        """
        Stop the Field systems.
        """
        self.is_running = False
        await self.propagation.stop()

    async def publish(self, contribution: Dict[str, Any]) -> str:
        """
        Publish a contribution to the Field.

        Args:
            contribution: Contribution to publish (must include provenance)

        Returns:
            Contribution ID
        """
        # Verify provenance
        if not await self.safety.verify_provenance(contribution):
            raise ValueError("Contribution lacks valid provenance")

        # Safety checks
        safety_result = await self.safety.check(contribution)
        if not safety_result["allowed"]:
            raise ValueError(f"Contribution rejected: {safety_result['reason']}")

        # Compute fitness
        fitness_score = await self.fitness.compute(contribution)
        contribution["fitness_score"] = fitness_score

        # Store contribution
        contribution_id = contribution.get("id", "")
        self.contributions[contribution_id] = contribution

        # Start propagation
        await self.propagation.propagate(contribution_id, contribution)

        return contribution_id

    async def sense(self, topic: str, trust_tier: int = 1) -> List[Dict[str, Any]]:
        """
        Sense contributions on a topic from the Field.

        Args:
            topic: Topic to query
            trust_tier: Minimum trust tier required

        Returns:
            List of contributions
        """
        # Query contributions
        matches = []
        for contribution in self.contributions.values():
            if self._matches_topic(contribution, topic):
                if contribution.get("trust_tier", 0) >= trust_tier:
                    matches.append(contribution)

        # Sort by fitness
        matches.sort(key=lambda c: c.get("fitness_score", 0.0), reverse=True)

        return matches

    async def attest(self, reuse_event: Dict[str, Any]) -> None:
        """
        Attest to reuse of a contribution (credit propagation).

        Args:
            reuse_event: Reuse event details
        """
        contribution_id = reuse_event.get("contribution_id", "")
        if contribution_id in self.contributions:
            contribution = self.contributions[contribution_id]
            contribution["reuse_count"] = contribution.get("reuse_count", 0) + 1

            # Update fitness based on reuse
            await self.fitness.update_on_reuse(contribution_id)

    async def query_provenance(self, contribution_id: str) -> Dict[str, Any]:
        """
        Query the provenance chain for a contribution.

        Args:
            contribution_id: Contribution to query

        Returns:
            Provenance information
        """
        if contribution_id not in self.contributions:
            return {"error": "contribution_not_found"}

        contribution = self.contributions[contribution_id]
        provenance = contribution.get("provenance", {})

        return {
            "contribution_id": contribution_id,
            "provenance": provenance,
            "trust_tier": contribution.get("trust_tier", 0),
            "fitness_score": contribution.get("fitness_score", 0.0),
        }

    def _matches_topic(self, contribution: Dict[str, Any], topic: str) -> bool:
        """
        Check if contribution matches a topic.

        Args:
            contribution: Contribution to check
            topic: Topic query

        Returns:
            True if matches
        """
        # TODO: Implement topic matching
        contribution_topics = contribution.get("topics", [])
        return topic in contribution_topics
