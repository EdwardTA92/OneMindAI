"""
Turn-taking controller - handles barge-in and gentle cutoffs.
"""

from typing import Dict, Any
import asyncio


class TurnTakingController:
    """
    Turn-taking controller for conversational flow.

    Handles:
    - Barge-in detection (user interrupts)
    - Gentle cutoffs (system yields turn)
    - Turn signals (explicit turn-taking cues)
    """

    def __init__(self):
        """
        Initialize the turn-taking controller.
        """
        self.user_is_speaking: bool = False
        self.system_is_speaking: bool = False
        self.barge_in_threshold: float = 0.5

    async def should_yield(self) -> bool:
        """
        Check if system should yield the turn.

        Returns:
            True if system should stop speaking
        """
        # Check for user barge-in
        if await self._detect_barge_in():
            return True

        # Check for natural pause points
        if await self._at_natural_pause():
            return True

        return False

    async def _detect_barge_in(self) -> bool:
        """
        Detect if user is attempting to interrupt.

        Returns:
            True if barge-in detected
        """
        # TODO: Implement barge-in detection
        # Monitor audio input for speech onset while system is speaking
        return False

    async def _at_natural_pause(self) -> bool:
        """
        Check if at a natural pause point.

        Returns:
            True if at natural pause
        """
        # TODO: Implement natural pause detection
        # Check sentence boundaries, prosody cues, etc.
        return False

    def signal_turn_start(self, speaker: str) -> None:
        """
        Signal that a turn has started.

        Args:
            speaker: "user" or "system"
        """
        if speaker == "user":
            self.user_is_speaking = True
            self.system_is_speaking = False
        elif speaker == "system":
            self.system_is_speaking = True
            self.user_is_speaking = False

    def signal_turn_end(self, speaker: str) -> None:
        """
        Signal that a turn has ended.

        Args:
            speaker: "user" or "system"
        """
        if speaker == "user":
            self.user_is_speaking = False
        elif speaker == "system":
            self.system_is_speaking = False
