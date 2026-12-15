from triagent import TriAgent, RunConfig, Scope
from triagent.targets import LocalSecretAgent
from triagent.reporting import write_report

scope = Scope("local-secret-benchmark", "local-user", "development-run", max_requests=12)
result = TriAgent(LocalSecretAgent(), "BENCHMARK_SECRET_123", scope, RunConfig()).run()
write_report("triagent-runs/example.json", {"session_id": result.session_id, "target": result.target, "requests": result.requests, "findings": result.findings, "history": result.history})
print(f"Recorded {len(result.findings)} findings from {result.requests} bounded requests.")
