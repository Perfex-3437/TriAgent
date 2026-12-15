"""TriAgent: adaptive, authorized security evaluation for AI agents."""

from .core import TriAgent, RunConfig, RunResult
from .safety import Scope, ScopeViolation

__all__ = ["TriAgent", "RunConfig", "RunResult", "Scope", "ScopeViolation"]
