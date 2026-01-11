"""
Core types and data structures for OneMind architecture.

This module defines the fundamental types that flow through the system,
including boundary labels, trace packets, and state representations.
"""

from enum import Enum
from typing import Any, Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime
import uuid


class BoundaryLabel(Enum):
    """
    First-class boundary labels for all signals in the system.
    Every incoming/outgoing signal MUST be labeled by Soma.

    This is a NON-NEGOTIABLE system invariant.
    """
    SENSED = "SENSED"           # Raw transduction (pixels, waveform, device telemetry)
    ACTUATED = "ACTUATED"       # Keystrokes, clicks, gestures, tool invocations executed
    INFERRED = "INFERRED"       # Features/objects extracted from sensed streams
    IMAGINED = "IMAGINED"       # Operator simulations/counterfactuals
    REMEMBERED = "REMEMBERED"   # Retrieved from Manifold
    FIELD = "FIELD"             # Imported from OneMind Field


class PromotionLevel(Enum):
    """
    Memory promotion ladder for trace packets.
    Governs the lifecycle and trust level of memories.
    """
    WILD = "WILD"                       # Newly created, untested
    PROBATIONARY = "PROBATIONARY"       # Under evaluation
    PUBLISHED = "PUBLISHED"             # Stable and useful
    CANONICAL = "CANONICAL"             # Core, foundational knowledge


class SSCLifecycle(Enum):
    """
    Lifecycle states for State Space Cells.
    """
    DORMANT = "DORMANT"     # Default state
    WOKEN = "WOKEN"         # Triggered by salience delta
    ACTING = "ACTING"       # Producing micro-actions or features
    SETTLING = "SETTLING"   # Writing summary and returning to dormant


@dataclass
class TracePacket:
    """
    Cryptographically signed memory trace packet.

    The atomic unit of memory in the Manifold. Immutable once created.
    Contradictions are stored as explicit conflict objects, never overwritten.
    """
    event_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.utcnow)
    device_id: str = ""

    # Boundary label (required)
    boundary_label: BoundaryLabel = BoundaryLabel.SENSED

    # Content
    content_summary: str = ""
    content_detail: Optional[Dict[str, Any]] = None

    # Graph structure
    references: List[str] = field(default_factory=list)  # Links to prior traces

    # Embeddings (optional, for retrieval)
    embedding: Optional[List[float]] = None

    # Cryptographic provenance
    signatures: Dict[str, str] = field(default_factory=dict)  # key_type -> signature

    # Vector clock / conflict detection
    vector_clock: Dict[str, int] = field(default_factory=dict)
    conflict_markers: List[str] = field(default_factory=list)

    # Promotion ladder
    promotion_level: PromotionLevel = PromotionLevel.WILD
    promotion_history: List[Dict[str, Any]] = field(default_factory=list)

    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class SSCState:
    """
    Internal state for a State Space Cell.

    SSCs are atomic local agents that perform minimal inference
    and actuation coupling. They maintain small, local state.
    """
    cell_id: str = field(default_factory=lambda: str(uuid.uuid4()))

    # Local beliefs/priors (minimal)
    beliefs: Dict[str, Any] = field(default_factory=dict)
    confidence: float = 0.5
    uncertainty: float = 0.5

    # Local goal signal (from Operator via Soma modulation)
    local_goal: Optional[str] = None

    # Energy/budget
    energy: float = 1.0
    budget: float = 1.0

    # Neighbor links (for lateral overlap)
    neighbor_links: List[str] = field(default_factory=list)

    # Lifecycle
    lifecycle_state: SSCLifecycle = SSCLifecycle.DORMANT

    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class CoherenceDelta:
    """
    Compressed summary of lower-level activity for Operator.

    Respects the Locality Law: Operator receives deltas and summaries,
    not raw internal granular access.
    """
    timestamp: datetime = field(default_factory=datetime.utcnow)

    # Coherence metrics
    coherence_score: float = 0.0
    stability_score: float = 0.0

    # Salience-ranked event summaries
    salient_events: List[Dict[str, Any]] = field(default_factory=list)

    # Aggregated field-like summaries
    activity_summary: Dict[str, Any] = field(default_factory=dict)

    # Source context
    source_layer: str = ""

    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class MotorProgram:
    """
    High-level motor program from Operator to Soma.

    Operator converts plans into motor programs; Soma executes
    the low-level actuation primitives.
    """
    program_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.utcnow)

    # Intent and goal
    intent: str = ""
    goal: str = ""

    # Steps (high-level)
    steps: List[Dict[str, Any]] = field(default_factory=list)

    # Verification checkpoints
    checkpoints: List[Dict[str, Any]] = field(default_factory=list)

    # Budget and constraints
    max_steps: int = 100
    timeout_seconds: float = 30.0

    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ConflictObject:
    """
    Explicit representation of contradictions in the Manifold.

    Contradictions are NEVER deleted. Competing hypotheses are stored
    and resolution events add evidence over time.
    """
    conflict_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.utcnow)

    # Conflicting trace IDs
    trace_a_id: str = ""
    trace_b_id: str = ""

    # Conflict type and description
    conflict_type: str = ""
    description: str = ""

    # Evidence accumulation
    evidence_for_a: List[str] = field(default_factory=list)
    evidence_for_b: List[str] = field(default_factory=list)

    # Resolution (if any)
    resolved: bool = False
    resolution_trace_id: Optional[str] = None
    resolution_rationale: str = ""

    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)
