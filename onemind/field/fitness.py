"""
Fitness scoring for contributions.

Fitness signals:
- Stability over time
- Cross-context utility
- Contradiction penalties
- Reuse by others
"""

from typing import Dict, Any
from datetime import datetime, timedelta


class FitnessScoring:
    """
    Fitness scoring system for Field contributions.

    Fitness signals:
    - Stability over time
    - Cross-context utility (reuse in different contexts)
    - Contradiction penalties
    - Reuse by others (credit propagation)
    """

    def __init__(self):
        """
        Initialize the fitness scoring system.
        """
        self.contribution_metrics: Dict[str, Dict[str, Any]] = {}

    async def compute(self, contribution: Dict[str, Any]) -> float:
        """
        Compute fitness score for a contribution.

        Args:
            contribution: Contribution to score

        Returns:
            Fitness score [0.0, 1.0]
        """
        contribution_id = contribution.get("id", "")

        # Initialize metrics if not present
        if contribution_id not in self.contribution_metrics:
            self.contribution_metrics[contribution_id] = {
                "creation_time": datetime.utcnow(),
                "reuse_count": 0,
                "contexts": set(),
                "contradiction_count": 0,
            }

        metrics = self.contribution_metrics[contribution_id]

        # Compute fitness components
        stability_score = self._compute_stability(metrics)
        utility_score = self._compute_utility(metrics)
        contradiction_penalty = self._compute_contradiction_penalty(metrics)

        # Weighted combination
        fitness = (
            0.3 * stability_score +
            0.5 * utility_score -
            0.2 * contradiction_penalty
        )

        return max(0.0, min(1.0, fitness))

    def _compute_stability(self, metrics: Dict[str, Any]) -> float:
        """
        Compute stability score (persistence over time).

        Args:
            metrics: Contribution metrics

        Returns:
            Stability score [0.0, 1.0]
        """
        creation_time = metrics.get("creation_time", datetime.utcnow())
        age_days = (datetime.utcnow() - creation_time).days

        # Stability increases with age (up to a point)
        stability = min(1.0, age_days / 30.0)
        return stability

    def _compute_utility(self, metrics: Dict[str, Any]) -> float:
        """
        Compute cross-context utility score.

        Args:
            metrics: Contribution metrics

        Returns:
            Utility score [0.0, 1.0]
        """
        reuse_count = metrics.get("reuse_count", 0)
        context_count = len(metrics.get("contexts", set()))

        # Utility based on reuse and diversity of contexts
        utility = min(1.0, (reuse_count * context_count) / 100.0)
        return utility

    def _compute_contradiction_penalty(self, metrics: Dict[str, Any]) -> float:
        """
        Compute penalty for contradictions.

        Args:
            metrics: Contribution metrics

        Returns:
            Contradiction penalty [0.0, 1.0]
        """
        contradiction_count = metrics.get("contradiction_count", 0)

        # Penalty increases with contradictions
        penalty = min(1.0, contradiction_count / 10.0)
        return penalty

    async def update_on_reuse(self, contribution_id: str) -> None:
        """
        Update fitness metrics when contribution is reused.

        Args:
            contribution_id: ID of contribution
        """
        if contribution_id in self.contribution_metrics:
            metrics = self.contribution_metrics[contribution_id]
            metrics["reuse_count"] = metrics.get("reuse_count", 0) + 1

    async def record_contradiction(self, contribution_id: str) -> None:
        """
        Record a contradiction involving this contribution.

        Args:
            contribution_id: ID of contribution
        """
        if contribution_id in self.contribution_metrics:
            metrics = self.contribution_metrics[contribution_id]
            metrics["contradiction_count"] = metrics.get("contradiction_count", 0) + 1
