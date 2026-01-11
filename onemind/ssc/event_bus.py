"""
SSC Event Bus for publish/subscribe communication.

SSCs communicate through the Soma event bus using publish/subscribe patterns.
"""

from typing import Callable, Dict, List, Any
import asyncio
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class SSCEvent:
    """
    Event published on the SSC event bus.
    """
    event_id: str
    timestamp: datetime = field(default_factory=datetime.utcnow)
    source_cell_id: str = ""
    event_type: str = ""
    payload: Dict[str, Any] = field(default_factory=dict)
    boundary_label: str = ""  # Must be set by Soma


class SSCEventBus:
    """
    Event bus for SSC communication.

    Implements publish/subscribe pattern for lateral communication
    between SSCs and vertical communication with Soma.
    """

    def __init__(self):
        """
        Initialize the SSC event bus.
        """
        self.subscribers: Dict[str, List[Callable]] = {}
        self.event_queue: asyncio.Queue = asyncio.Queue()
        self.is_running: bool = False

    async def start(self) -> None:
        """
        Start the event bus processing loop.
        """
        self.is_running = True
        await self._process_events()

    async def stop(self) -> None:
        """
        Stop the event bus processing loop.
        """
        self.is_running = False

    def subscribe(self, event_type: str, callback: Callable) -> None:
        """
        Subscribe to events of a specific type.

        Args:
            event_type: Type of event to subscribe to
            callback: Async function to call when event is published
        """
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)

    def unsubscribe(self, event_type: str, callback: Callable) -> None:
        """
        Unsubscribe from events of a specific type.

        Args:
            event_type: Type of event to unsubscribe from
            callback: Callback function to remove
        """
        if event_type in self.subscribers:
            self.subscribers[event_type] = [
                cb for cb in self.subscribers[event_type] if cb != callback
            ]

    async def publish(self, event: SSCEvent) -> None:
        """
        Publish an event to the bus.

        Args:
            event: SSCEvent to publish
        """
        await self.event_queue.put(event)

    async def _process_events(self) -> None:
        """
        Internal event processing loop.
        """
        while self.is_running:
            try:
                event = await asyncio.wait_for(
                    self.event_queue.get(),
                    timeout=1.0
                )

                # Dispatch to subscribers
                if event.event_type in self.subscribers:
                    for callback in self.subscribers[event.event_type]:
                        # Run callbacks concurrently
                        asyncio.create_task(callback(event))

            except asyncio.TimeoutError:
                continue
            except Exception as e:
                # TODO: Proper error handling and logging
                print(f"Error processing event: {e}")

    def get_stats(self) -> Dict[str, Any]:
        """
        Get event bus statistics.

        Returns:
            Statistics about the event bus
        """
        return {
            "is_running": self.is_running,
            "subscriber_count": sum(len(subs) for subs in self.subscribers.values()),
            "event_types": list(self.subscribers.keys()),
            "queue_size": self.event_queue.qsize(),
        }
