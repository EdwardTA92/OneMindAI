"""
Metabolic regulation - budgets, wake/sleep, safety.

Manages resource allocation and system regulation.
"""

from typing import Dict, Any, List
import asyncio
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class BudgetPolicy:
    """
    Resource budget policy.
    """
    attention_budget: float = 1.0
    energy_budget: float = 1.0
    token_budget: int = 100000
    time_budget_seconds: float = 300.0
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SafetyPolicy:
    """
    Safety gates and permission scopes.
    """
    allowed_actions: List[str] = field(default_factory=list)
    blocked_actions: List[str] = field(default_factory=list)
    require_confirmation: List[str] = field(default_factory=list)
    permission_scopes: Dict[str, bool] = field(default_factory=dict)


class MetabolismRegulator:
    """
    Metabolic regulation system.

    Responsibilities:
    - Attention budgets and priority queues
    - Wake/sleep scheduling (circadian-inspired)
    - Safety gates and permission scopes
    """

    def __init__(self):
        """
        Initialize the metabolism regulator.
        """
        self.is_running: bool = False
        self.budget_policy = BudgetPolicy()
        self.safety_policy = SafetyPolicy()

        self.is_awake: bool = True
        self.circadian_phase: float = 0.0  # [0.0, 1.0] representing 24h cycle

    async def start(self) -> None:
        """
        Start the metabolism regulator.
        """
        self.is_running = True
        # TODO: Start circadian rhythm loop

    async def stop(self) -> None:
        """
        Stop the metabolism regulator.
        """
        self.is_running = False

    async def update_budgets(self, budgets: Dict[str, Any]) -> None:
        """
        Update resource budgets (modulation from Operator).

        Args:
            budgets: New budget values
        """
        if "attention_budget" in budgets:
            self.budget_policy.attention_budget = budgets["attention_budget"]
        if "energy_budget" in budgets:
            self.budget_policy.energy_budget = budgets["energy_budget"]
        if "token_budget" in budgets:
            self.budget_policy.token_budget = budgets["token_budget"]
        if "time_budget_seconds" in budgets:
            self.budget_policy.time_budget_seconds = budgets["time_budget_seconds"]

    def check_budget(self, resource: str, amount: float) -> bool:
        """
        Check if sufficient budget is available for a resource.

        Args:
            resource: Resource type (attention, energy, tokens, time)
            amount: Amount needed

        Returns:
            True if budget is available
        """
        if resource == "attention":
            return self.budget_policy.attention_budget >= amount
        elif resource == "energy":
            return self.budget_policy.energy_budget >= amount
        elif resource == "tokens":
            return self.budget_policy.token_budget >= amount
        elif resource == "time":
            return self.budget_policy.time_budget_seconds >= amount
        return False

    def consume_budget(self, resource: str, amount: float) -> bool:
        """
        Consume budget for a resource.

        Args:
            resource: Resource type
            amount: Amount to consume

        Returns:
            True if consumption succeeded
        """
        if not self.check_budget(resource, amount):
            return False

        if resource == "attention":
            self.budget_policy.attention_budget -= amount
        elif resource == "energy":
            self.budget_policy.energy_budget -= amount
        elif resource == "tokens":
            self.budget_policy.token_budget -= int(amount)
        elif resource == "time":
            self.budget_policy.time_budget_seconds -= amount

        return True

    async def should_sleep(self) -> bool:
        """
        Determine if the system should enter sleep mode.

        Returns:
            True if sleep is recommended
        """
        # TODO: Implement circadian-inspired sleep scheduling
        # Consider budget depletion, time of day, activity level, etc.
        return False

    async def sleep(self) -> None:
        """
        Enter sleep mode (consolidation, cleanup, recharge).
        """
        self.is_awake = False
        # TODO: Implement sleep phase (memory consolidation, etc.)
        await asyncio.sleep(1.0)  # Placeholder
        self.is_awake = True

    def check_safety(self, action: str) -> Dict[str, Any]:
        """
        Check if an action passes safety gates.

        Args:
            action: Action to check

        Returns:
            Safety check result
        """
        if action in self.safety_policy.blocked_actions:
            return {"allowed": False, "reason": "blocked_action"}

        if action in self.safety_policy.require_confirmation:
            return {"allowed": False, "reason": "confirmation_required"}

        if self.safety_policy.allowed_actions and action not in self.safety_policy.allowed_actions:
            return {"allowed": False, "reason": "not_in_allowlist"}

        return {"allowed": True, "reason": "passed"}

    def update_safety_policy(self, policy_updates: Dict[str, Any]) -> None:
        """
        Update safety policy (typically from configuration or user).

        Args:
            policy_updates: New policy values
        """
        if "allowed_actions" in policy_updates:
            self.safety_policy.allowed_actions = policy_updates["allowed_actions"]
        if "blocked_actions" in policy_updates:
            self.safety_policy.blocked_actions = policy_updates["blocked_actions"]
        if "require_confirmation" in policy_updates:
            self.safety_policy.require_confirmation = policy_updates["require_confirmation"]
        if "permission_scopes" in policy_updates:
            self.safety_policy.permission_scopes.update(policy_updates["permission_scopes"])
