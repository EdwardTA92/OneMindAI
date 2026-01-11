"""
FieldMCP - MCP interface for Field operations.

Tools:
- publish
- sense
- attest
- query_provenance
"""

from typing import Dict, Any, List
from onemind.field.field import Field


class FieldMCP:
    """
    MCP interface for Field (global commons) operations.
    """

    def __init__(self, field: Field):
        """
        Initialize FieldMCP.

        Args:
            field: Field instance to wrap
        """
        self.field = field

    async def publish(self, contribution: Dict[str, Any]) -> Dict[str, Any]:
        """
        Publish a contribution to the Field.

        Args:
            contribution: Contribution data (must include provenance)

        Returns:
            Publication result
        """
        try:
            contribution_id = await self.field.publish(contribution)

            return {
                "status": "success",
                "contribution_id": contribution_id,
            }
        except ValueError as e:
            return {
                "status": "failed",
                "error": str(e),
            }

    async def sense(self, topic: str, trust_tier: int = 1) -> Dict[str, Any]:
        """
        Sense contributions on a topic.

        Args:
            topic: Topic to query
            trust_tier: Minimum trust tier

        Returns:
            Matching contributions
        """
        contributions = await self.field.sense(topic, trust_tier)

        return {
            "status": "success",
            "contributions": contributions,
            "count": len(contributions),
        }

    async def attest(self, reuse_event: Dict[str, Any]) -> Dict[str, Any]:
        """
        Attest to reuse of a contribution.

        Args:
            reuse_event: Reuse event details

        Returns:
            Attestation result
        """
        await self.field.attest(reuse_event)

        return {
            "status": "success",
            "reuse_event": reuse_event,
        }

    async def query_provenance(self, contribution_id: str) -> Dict[str, Any]:
        """
        Query provenance for a contribution.

        Args:
            contribution_id: Contribution to query

        Returns:
            Provenance information
        """
        provenance = await self.field.query_provenance(contribution_id)

        return {
            "status": "success",
            "provenance": provenance,
        }
