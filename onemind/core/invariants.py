"""
System invariants and architectural principles for OneMind.

These are NON-NEGOTIABLE constraints that govern the entire system.
"""

from typing import Dict, Any


LOCALITY_LAW: Dict[str, str] = {
    "principle": "No layer has global granular access",
    "constraint_1": "Operator receives compressed deltas/coherence summaries, not raw internal detail",
    "constraint_2": "Downward influence is bias/modulation (thresholds/budgets), not direct micromanagement",
    "constraint_3": "Each SSC treats everything else as environment",
    "rationale": "Prevents omniscient controllers; enables emergent coordination via bidirectional coupling",
}


SYSTEM_INVARIANTS: Dict[str, Any] = {
    "locality_law": LOCALITY_LAW,

    "boundary_labels_everywhere": {
        "principle": "Every signal must be labeled with a BoundaryLabel by Soma",
        "labels": ["SENSED", "ACTUATED", "INFERRED", "IMAGINED", "REMEMBERED", "FIELD"],
        "enforcement": "Soma is the only component that directly interfaces with sensors/actuators",
    },

    "downward_influence_as_modulation": {
        "principle": "Higher layers modulate lower layers via bias/thresholds, not direct control",
        "examples": [
            "Operator sets budgets and priorities, not direct SSC state",
            "Operator sends motor programs, not individual cursor coordinates",
        ],
    },

    "immutable_memory_history": {
        "principle": "Memory trace packets are immutable once created",
        "conflict_handling": "Contradictions stored as explicit ConflictObjects, never deleted",
        "resolution": "Resolution events add evidence; history preserved",
    },

    "provenance_required": {
        "principle": "Propagation in Field requires cryptographic provenance",
        "enforcement": "TracePackets must be signed; fitness scoring considers provenance",
    },

    "fractal_holographic": {
        "principle": "System is self-similar across scales",
        "operational_meaning": [
            "SSC clusters create emergent macro-states when coherence exceeds thresholds",
            "Coordination via bidirectional delta coupling, not centralized state",
            "Each layer operates on local deltas and compressed summaries",
        ],
    },
}


def validate_boundary_label(label: str) -> bool:
    """
    Validate that a boundary label is one of the canonical labels.

    This is a critical system invariant check.
    """
    valid_labels = {"SENSED", "ACTUATED", "INFERRED", "IMAGINED", "REMEMBERED", "FIELD"}
    return label in valid_labels


def validate_locality_constraint(
    requesting_layer: str,
    target_layer: str,
    access_type: str
) -> bool:
    """
    Validate that a cross-layer access respects the Locality Law.

    Args:
        requesting_layer: The layer requesting access
        target_layer: The layer being accessed
        access_type: Type of access ("read_delta", "read_raw", "modulate", "control")

    Returns:
        True if access is permitted, False otherwise
    """
    # Operator can only read deltas/summaries from Soma, not raw state
    if requesting_layer == "Operator" and target_layer == "Soma":
        if access_type == "read_raw":
            return False
        elif access_type in ["read_delta", "modulate"]:
            return True

    # Operator can only modulate SSCs via Soma, not control directly
    if requesting_layer == "Operator" and target_layer == "SSC":
        if access_type == "control":
            return False
        elif access_type == "modulate":
            return True

    # Default: check is passed (expand as needed)
    return True
