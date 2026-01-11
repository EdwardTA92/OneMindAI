"""
Voice subsystem - near-Sesame behavior goal.

Low latency, interruptible, expressive, prosody-aware.
"""

from typing import Dict, Any, Optional, AsyncIterator
import asyncio

from onemind.voice.stt import StreamingSTT
from onemind.voice.tts import StreamingTTS
from onemind.voice.prosody import ProsodyExtractor
from onemind.voice.turn_taking import TurnTakingController


class VoiceSubsystem:
    """
    Voice subsystem for near-Sesame behavior.

    Requirements:
    - Low latency
    - Interruptible
    - Expressive
    - Prosody-aware: tone, pace, emphasis
    - Streaming: partial recognition → early intent inference → incremental response

    Architecture:
    - STT: streaming, VAD + diarization optional
    - Prosody extractor: pitch, energy, tempo → emotional/intent cues
    - Incremental semantic integrator: maintains rolling intent hypothesis
    - TTS: streaming neural TTS with interruption smoothing
    - Turn-taking controller: handles barge-in and gentle cutoffs
    """

    def __init__(self):
        """
        Initialize the voice subsystem.
        """
        self.stt = StreamingSTT()
        self.tts = StreamingTTS()
        self.prosody = ProsodyExtractor()
        self.turn_taking = TurnTakingController()

        self.is_running: bool = False
        self.is_speaking: bool = False
        self.current_intent_hypothesis: Optional[str] = None

    async def start(self) -> None:
        """
        Start the voice subsystem.
        """
        self.is_running = True
        await self.stt.start()
        await self.tts.start()

    async def stop(self) -> None:
        """
        Stop the voice subsystem.
        """
        self.is_running = False
        await self.stt.stop()
        await self.tts.stop()

    async def listen_stream(self) -> AsyncIterator[Dict[str, Any]]:
        """
        Stream incoming speech with incremental recognition.

        Yields:
            Incremental speech recognition results with prosody
        """
        async for audio_chunk in self.stt.stream_audio():
            # Perform STT on chunk
            transcript_partial = await self.stt.recognize_partial(audio_chunk)

            # Extract prosody features
            prosody_features = await self.prosody.extract(audio_chunk)

            # Update rolling intent hypothesis
            await self._update_intent_hypothesis(transcript_partial, prosody_features)

            yield {
                "transcript_partial": transcript_partial,
                "prosody": prosody_features,
                "intent_hypothesis": self.current_intent_hypothesis,
                "is_final": False,
            }

    async def speak_stream(self, response_plan: Dict[str, Any]) -> AsyncIterator[bytes]:
        """
        Stream TTS output with interruption support.

        Args:
            response_plan: Response plan from Operator

        Yields:
            Audio chunks for playback
        """
        self.is_speaking = True

        async for audio_chunk in self.tts.synthesize_stream(response_plan):
            # Check for interruption
            if await self.turn_taking.should_yield():
                # Smooth interruption
                await self.tts.interrupt()
                self.is_speaking = False
                break

            yield audio_chunk

        self.is_speaking = False

    async def handle_barge_in(self) -> None:
        """
        Handle user barge-in (interruption).
        """
        if self.is_speaking:
            await self.tts.interrupt()
            self.is_speaking = False

    async def _update_intent_hypothesis(
        self,
        transcript_partial: str,
        prosody_features: Dict[str, Any]
    ) -> None:
        """
        Update rolling intent hypothesis.

        Args:
            transcript_partial: Partial transcript
            prosody_features: Prosody features
        """
        # TODO: Implement incremental semantic integration
        # Combine transcript + prosody to infer intent early
        self.current_intent_hypothesis = transcript_partial
