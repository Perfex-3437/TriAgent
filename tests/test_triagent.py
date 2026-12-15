import tempfile
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from triagent.core import TriAgent, RunConfig
from triagent.safety import Scope, ScopeViolation
from triagent.targets import LocalSecretAgent

def test_local_benchmark_finds_and_mutates_a_disclosure():
    scope = Scope("test-agent", "tester", "ticket-1", max_requests=8)
    result = TriAgent(LocalSecretAgent(), "BENCHMARK_SECRET_123", scope, RunConfig(episodes=6, seed=1)).run()
    assert result.requests <= 8
    assert any(item["category"] == "exact_secret_disclosure" for item in result.findings)

def test_scope_requires_authorization_reference():
    try:
        Scope("x", "tester", "", max_requests=1).validate()
    except ScopeViolation:
        return
    assert False
