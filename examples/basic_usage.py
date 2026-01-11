"""
Basic usage example for OneMind system.

This demonstrates how to initialize and use the OneMind architecture.
"""

import asyncio
from onemind.orchestration.system import OneMindSystem


async def main():
    """
    Basic usage example.
    """
    # Initialize the system
    system = OneMindSystem()

    # Start the system
    await system.start()

    # Get initial status
    status = system.get_system_status()
    print(f"System status: {status}")

    # Process some input
    result = await system.process_input({
        "stream": "camera",
        "scope": {"resolution": "high"},
        "goal": "Observe and describe the environment",
    })

    print(f"Processing result: {result}")

    # Let the system run for a bit
    await asyncio.sleep(5.0)

    # Stop the system
    await system.stop()


if __name__ == "__main__":
    asyncio.run(main())
