"""
OneMind Manifold (Memory) module.

Long-term memory + lineage + evidence + evolution.
Cryptographically signed trace substrate.
"""

from onemind.manifold.manifold import Manifold
from onemind.manifold.storage import TraceStorage
from onemind.manifold.promotion import PromotionLadder
from onemind.manifold.retrieval import RetrievalSystem
from onemind.manifold.contradiction import ContradictionHandler
from onemind.manifold.lineage import LineageTracker

__all__ = [
    "Manifold",
    "TraceStorage",
    "PromotionLadder",
    "RetrievalSystem",
    "ContradictionHandler",
    "LineageTracker",
]
