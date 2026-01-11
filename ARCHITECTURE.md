# OneMind Architecture - Technical Documentation

## Overview

OneMind is a modular, biology-faithful intelligence architecture built from local, subjective state spaces. The system is designed around the principle of **locality**: no component has omniscient access to the entire system.

## Core Principles

### 1. Locality Law (Non-Negotiable)
- No layer has global granular access
- Operator receives compressed deltas/summaries, NOT raw internal state
- Downward influence is bias/modulation, NOT direct control
- Each SSC treats everything else as environment

### 2. Boundary Labels Everywhere (Non-Negotiable)
Every signal MUST be labeled by Soma with one of:
- `SENSED`: Raw transduction
- `ACTUATED`: Executed actions
- `INFERRED`: Extracted features
- `IMAGINED`: Operator simulations
- `REMEMBERED`: Retrieved from Manifold
- `FIELD`: Imported from Field

### 3. Immutable Memory History (Non-Negotiable)
- Trace packets are immutable once created
- Contradictions stored as explicit ConflictObjects
- Resolution adds evidence, never deletes history

### 4. Provenance Required (Non-Negotiable)
- Field propagation requires cryptographic provenance
- TracePackets must be signed
- Fitness scoring considers provenance strength

## Component Architecture

### State Space Cells (SSC)
**Location:** `onemind/ssc/`

Atomic local inference units that:
- Maintain small local state models
- Minimize prediction error locally
- Form clusters when coherence exceeds thresholds
- Communicate via event bus

**Key Files:**
- `cell.py`: Individual SSC implementation
- `cluster.py`: Emergent macro-state management
- `event_bus.py`: Publish/subscribe communication

### OneMind Soma (Body)
**Location:** `onemind/soma/`

The embodied substrate - ONLY component with direct sensor/actuator access.

**Subsystems:**
- **Transduction** (`transduction.py`): Eyes/Ears/Telemetry
- **Actuation** (`actuation.py`): Hands/Muscles/Tools
- **Proprioception** (`proprioception.py`): Error feedback
- **Metabolism** (`metabolism.py`): Budgets/Wake-Sleep/Safety
- **Boundary Labeler** (`boundary.py`): Signal labeling

**Key Files:**
- `soma.py`: Main Soma coordinator

### OneMind Operator (Self/Brain)
**Location:** `onemind/operator/`

Cognitive closure and executive function.

**Capabilities:**
- **Planning** (`planning.py`): Multi-step plans with checkpoints
- **Causal Reasoning** (`causal.py`): Do-operator interventions
- **Language** (`language.py`): Interpretation and generation
- **Motor Cortex** (`motor_cortex.py`): Plan → motor program conversion
- **Reflection** (`reflection.py`): Internal simulation

**Key Files:**
- `operator.py`: Main Operator coordinator

### OneMind Manifold (Memory)
**Location:** `onemind/manifold/`

Long-term memory with cryptographic lineage.

**Subsystems:**
- **Storage** (`storage.py`): Immutable trace storage
- **Promotion Ladder** (`promotion.py`): Wild → Canonical
- **Retrieval** (`retrieval.py`): Context-specific, gravity-well behavior
- **Contradiction Handler** (`contradiction.py`): Explicit conflict objects
- **Lineage Tracker** (`lineage.py`): Credit propagation

**Key Files:**
- `manifold.py`: Main Manifold coordinator

### OneMind Voice
**Location:** `onemind/voice/`

Near-Sesame behavior goal: low latency, interruptible, expressive.

**Subsystems:**
- **STT** (`stt.py`): Streaming speech-to-text
- **TTS** (`tts.py`): Streaming text-to-speech with interruption
- **Prosody** (`prosody.py`): Emotional/intent cues
- **Turn Taking** (`turn_taking.py`): Barge-in handling

**Key Files:**
- `voice.py`: Main Voice coordinator

### OneMind Field
**Location:** `onemind/field/`

Global commons for socialization and evolutionary selection.

**Subsystems:**
- **Propagation** (`propagation.py`): Contribution spreading
- **Fitness Scoring** (`fitness.py`): Stability/Utility/Contradiction metrics
- **Safety Layer** (`safety.py`): Anti-capture mechanisms

**Key Files:**
- `field.py`: Main Field coordinator

## System Integration

### Orchestration Layer
**Location:** `onemind/orchestration/`

Coordinates all components into a unified organism.

**Key Files:**
- `system.py`: OneMindSystem - main integration point
- `loops.py`: Four fundamental loops

### The Four Loops

1. **Perception Loop**: World → Soma transduction → local deltas → Operator interpretation
2. **Action Loop**: Operator intent → motor program → Soma actuation → error feedback
3. **Memory Loop**: Events → Manifold traces → promotion → retrieval
4. **Social Loop**: Manifold exports → Field propagation → selection → imports

## MCP Interfaces

**Location:** `onemind/mcp/`

Model Context Protocol interfaces for external interaction.

**Available Interfaces:**
- `ManifoldMCP`: Memory operations
- `SomaMCP`: Sensing and actuation
- `OperatorMCP`: Planning and execution
- `FieldMCP`: Social operations

## Development Phases

### Phase A: Core Skeleton Online ← **CURRENT**
- [x] Freeze schemas
- [x] Manifold trace packets + promotion ladder
- [x] Soma event bus + boundary labeling
- [x] Operator planning + basic action loop

### Phase B: Embodied Control
- [ ] Cursor/keyboard actuation primitives
- [ ] UI state diffing + proprioception
- [ ] Permission scopes and safety gates

### Phase C: Voice-First Excellence
- [ ] Streaming STT + prosody features
- [ ] Interruptible streaming TTS
- [ ] Turn-taking controller

### Phase D: Field Socialization
- [ ] Publish/sense pipeline
- [ ] Provenance + trust tiers
- [ ] Basic fitness scoring

### Phase E: Evolution + Economics
- [ ] Reuse credit propagation
- [ ] Lineage weighting
- [ ] Graduation/phase transition policy

## Getting Started

### Installation

```bash
cd OneMindAI
pip install -e .
```

### Basic Usage

```python
import asyncio
from onemind.orchestration.system import OneMindSystem

async def main():
    system = OneMindSystem()
    await system.start()

    result = await system.process_input({
        "stream": "camera",
        "goal": "Observe environment",
    })

    await system.stop()

asyncio.run(main())
```

### Running Examples

```bash
python examples/basic_usage.py
```

## Core Types

**Location:** `onemind/core/types.py`

Key data structures:
- `TracePacket`: Immutable memory trace
- `BoundaryLabel`: Signal classification
- `PromotionLevel`: Memory trust level
- `SSCState`: State space cell state
- `CoherenceDelta`: Compressed summary for Operator
- `MotorProgram`: High-level action specification
- `ConflictObject`: Explicit contradiction

## Testing

```bash
pytest tests/
```

## Contributing

This is scaffolding - all TODO markers indicate areas requiring implementation.

Priority areas:
1. Sensor/actuator primitives
2. Actual planning algorithms
3. Memory retrieval mechanisms
4. Field propagation logic

## License

TBD
