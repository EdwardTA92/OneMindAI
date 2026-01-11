"""
MCP (Model Context Protocol) tool interfaces for OneMind.

These interfaces allow external systems to interact with OneMind components.
"""

from onemind.mcp.manifold_mcp import ManifoldMCP
from onemind.mcp.soma_mcp import SomaMCP
from onemind.mcp.operator_mcp import OperatorMCP
from onemind.mcp.field_mcp import FieldMCP

__all__ = [
    "ManifoldMCP",
    "SomaMCP",
    "OperatorMCP",
    "FieldMCP",
]
