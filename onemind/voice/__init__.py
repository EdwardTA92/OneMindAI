"""
OneMind Voice subsystem.

Near-Sesame behavior goal: low latency, interruptible, expressive, prosody-aware.
"""

from onemind.voice.voice import VoiceSubsystem
from onemind.voice.stt import StreamingSTT
from onemind.voice.tts import StreamingTTS
from onemind.voice.prosody import ProsodyExtractor
from onemind.voice.turn_taking import TurnTakingController

__all__ = [
    "VoiceSubsystem",
    "StreamingSTT",
    "StreamingTTS",
    "ProsodyExtractor",
    "TurnTakingController",
]
