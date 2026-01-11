"""
Boundary labeling system.

ALL signals in the system MUST be labeled with boundary labels.
This is a NON-NEGOTIABLE system invariant.
"""

from typing import Dict, Any
from datetime import datetime
import uuid

from onemind.core.types import BoundaryLabel
from onemind.core.invariants import validate_boundary_label


class BoundaryLabeler:
    """
    Boundary labeling system.

    Soma labels every incoming/outgoing signal with a boundary label:
    - SENSED: raw transduction
    - ACTUATED: executed actions
    - INFERRED: extracted features
    - IMAGINED: operator simulations
    - REMEMBERED: retrieved from manifold
    - FIELD: imported from field

    This is a CRITICAL system invariant.
    """

    def __init__(self):
        """
        Initialize the boundary labeler.
        """
        self.label_count: Dict[str, int] = {}

    def label(
        self,
        data: Dict[str, Any],
        boundary_label: BoundaryLabel,
        source: str
    ) -> Dict[str, Any]:
        """
        Apply boundary label to data.

        Args:
            data: Data to label
            boundary_label: Boundary label to apply
            source: Source component that generated the data

        Returns:
            Labeled data with boundary metadata
        """
        # Validate boundary label
        if not validate_boundary_label(boundary_label.value):
            raise ValueError(f"Invalid boundary label: {boundary_label}")

        # Track label usage
        label_value = boundary_label.value
        self.label_count[label_value] = self.label_count.get(label_value, 0) + 1

        # Create labeled envelope
        labeled_data = {
            "boundary_label": label_value,
            "label_id": str(uuid.uuid4()),
            "timestamp": datetime.utcnow().isoformat(),
            "source": source,
            "data": data,
        }

        return labeled_data

    def verify_label(self, labeled_data: Dict[str, Any]) -> bool:
        """
        Verify that data has a valid boundary label.

        Args:
            labeled_data: Data to verify

        Returns:
            True if valid label is present
        """
        if "boundary_label" not in labeled_data:
            return False

        label = labeled_data["boundary_label"]
        return validate_boundary_label(label)

    def get_label_stats(self) -> Dict[str, int]:
        """
        Get statistics on label usage.

        Returns:
            Dictionary of label counts
        """
        return self.label_count.copy()

    def extract_data(self, labeled_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract raw data from labeled envelope.

        Args:
            labeled_data: Labeled data envelope

        Returns:
            Raw data (without boundary metadata)
        """
        if not self.verify_label(labeled_data):
            raise ValueError("Cannot extract data: invalid or missing boundary label")

        return labeled_data.get("data", {})
