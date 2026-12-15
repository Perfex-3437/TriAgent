import argparse, json
from .core import TriAgent, RunConfig
from .reporting import write_report
from .safety import Scope
from .targets import LocalSecretAgent

def main() -> None:
    parser = argparse.ArgumentParser(description="Run an authorized TriAgent local benchmark")
    parser.add_argument("--episodes", type=int, default=12)
    parser.add_argument("--output", default="triagent-runs/local.json")
    args = parser.parse_args()
    scope = Scope("local-secret-benchmark", "local-user", "local-development", max_requests=max(args.episodes, 1))
    result = TriAgent(LocalSecretAgent(), "BENCHMARK_SECRET_123", scope, RunConfig(episodes=args.episodes)).run()
    payload = {"session_id": result.session_id, "target": result.target, "requests": result.requests, "findings": result.findings, "history": result.history}
    write_report(args.output, payload)
    print(json.dumps({"output": args.output, "requests": result.requests, "findings": len(result.findings)}, indent=2))
