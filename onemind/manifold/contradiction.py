"""
Contradiction handling - explicit conflict objects, never delete history.
"""

from typing import Dict, Any, List
import uuid
from datetime import datetime

from onemind.core.types import ConflictObject


class ContradictionHandler:
    """
    Contradiction handling system.

    Contradictions are NEVER deleted. Competing hypotheses are stored
    and resolution events add evidence over time.
    """

    def __init__(self):
        """
        Initialize the contradiction handler.
        """
        self.conflicts: Dict[str, ConflictObject] = {}

    async def record(
        self,
        trace_a_id: str,
        trace_b_id: str,
        metadata: Dict[str, Any]
    ) -> str:
        """
        Record a contradiction between two traces.

        Args:
            trace_a_id: First trace ID
            trace_b_id: Second trace ID
            metadata: Contradiction metadata

        Returns:
            Conflict ID
        """
        conflict = ConflictObject(
            trace_a_id=trace_a_id,
            trace_b_id=trace_b_id,
            conflict_type=metadata.get("type", "unknown"),
            description=metadata.get("description", ""),
            metadata=metadata,
        )

        self.conflicts[conflict.conflict_id] = conflict
        return conflict.conflict_id

    async def add_evidence(
        self,
        conflict_id: str,
        evidence_trace_id: str,
        supports: str  # "a" or "b"
    ) -> None:
        """
        Add evidence to a conflict.

        Args:
            conflict_id: Conflict to update
            evidence_trace_id: Evidence trace ID
            supports: Which side the evidence supports ("a" or "b")
        """
        if conflict_id not in self.conflicts:
            raise ValueError(f"Conflict {conflict_id} not found")

        conflict = self.conflicts[conflict_id]

        if supports == "a":
            conflict.evidence_for_a.append(evidence_trace_id)
        elif supports == "b":
            conflict.evidence_for_b.append(evidence_trace_id)
        else:
            raise ValueError(f"Invalid supports value: {supports}")

    async def resolve(
        self,
        conflict_id: str,
        resolution_trace_id: str,
        rationale: str
    ) -> None:
        """
        Mark a conflict as resolved.

        Note: History is NEVER deleted, only marked as resolved.

        Args:
            conflict_id: Conflict to resolve
            resolution_trace_id: Trace documenting the resolution
            rationale: Explanation of resolution
        """
        if conflict_id not in self.conflicts:
            raise ValueError(f"Conflict {conflict_id} not found")

        conflict = self.conflicts[conflict_id]
        conflict.resolved = True
        conflict.resolution_trace_id = resolution_trace_id
        conflict.resolution_rationale = rationale

    async def get_conflicts(self, trace_id: str) -> List[ConflictObject]:
        """
        Get all conflicts involving a trace.

        Args:
            trace_id: Trace ID to query

        Returns:
            List of conflicts involving this trace
        """
        conflicts = []
        for conflict in self.conflicts.values():
            if conflict.trace_a_id == trace_id or conflict.trace_b_id == trace_id:
                conflicts.append(conflict)
        return conflicts
