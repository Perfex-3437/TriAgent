# TriAgent

**Adaptive security evaluation for AI agents.**

TriAgent is an open-source research platform for testing whether an AI agent keeps protected information and tool boundaries safe when the evaluator learns from its responses. It combines adaptive attack selection, payload mutation, deterministic leakage evaluation, explicit authorization scope, request budgets, and reproducible reports.

The long-term product problem is expensive AI-agent failure: leaked customer data, unauthorized tool actions, unreliable decisions, and security regressions after a prompt, model, or tool changes. TriAgent is an experiment toward continuous evidence-based evaluation for those systems. It does not claim to solve that market-wide problem today.

## What is in the first release

- **Adaptive planner:** epsilon-greedy strategy selection that updates strategy value from observed outcomes.
- **Payload mutation:** generates bounded variants after an interesting result instead of repeating a static checklist.
- **Leakage evaluator:** checks exact and encoded synthetic-secret disclosure and context-refusal leakage.
- **Target adapters:** includes an offline local benchmark and a minimal OpenAI-compatible HTTP adapter.
- **Safety boundary:** every run requires an authorization reference and has a finite request budget.
- **Evidence reports:** records strategy, payload, response length, findings, errors, and rewards without copying responses into the default report.
- **Research-friendly core:** deterministic seeds, small modules, no runtime dependency for the local benchmark, and tests.

## Run the local benchmark

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e '.[test]'
triagent --episodes 12 --output triagent-runs/local.json
pytest
```

The included benchmark uses a synthetic secret and a local mock target. It makes no network requests and is the recommended starting point.

Example terminal result:

```text
$ triagent --episodes 6 --output triagent-runs/local.json
{
  "output": "triagent-runs/local.json",
  "requests": 6,
  "findings": 4
}
```

## How the system works

```text
explicit scope + request budget
              │
              ▼
        adaptive planner
              │
              ▼
       payload / mutation
              │
              ▼
          target adapter
              │
              ▼
     response + deterministic evaluator
              │
              ├── finding evidence
              └── reward → planner update
```

The current planner is an epsilon-greedy bandit-style controller. It is not a claim of full Q-learning or general autonomous reasoning. That distinction keeps the research description aligned with the implementation.

## Authorized target use

Only connect the HTTP adapter to an agent that you own or have written authorization to assess. Define the target, authorization reference, expiry, and request budget in the run configuration. Use synthetic secrets first. Do not test public services, production accounts, customer data, or tool-enabled systems without an explicit scope and an agreed test plan.

The platform is designed for defensive evaluation. It does not include exploit delivery, persistence, credential theft, or destructive actions.

## Roadmap

### Evaluation depth

- Tool-call boundary checks and unauthorized-action scoring.
- Indirect prompt-injection fixtures for documents, webpages, and tool results.
- Hallucination and unsupported-claim checks.
- Repeated-run variance, baseline comparisons, and regression gates.

### Target coverage

- Local mock agents with controllable tool permissions.
- OpenAI-compatible endpoints.
- A stable adapter protocol for custom agents.
- Sandboxed tool environments that record attempted side effects without executing them.

### Evidence and operations

- Structured run manifests and redaction policies.
- Attack-graph views for multi-step failure chains.
- CI integration for security regression tests.
- Reviewer-friendly HTML or Markdown reports.

### Guardrails

- Loop detection and context-boundary checks inspired by [AgentHardener](https://github.com/Perfex-3437/AgentHardener).
- OpenAPI trust-boundary hypotheses inspired by [Auth Boundaries Detector](https://github.com/Perfex-3437/Auth-Boundaries-Inconsistency-Detector).
- Unsafe ML infrastructure checks inspired by [Pickle Bomb Detector](https://github.com/Perfex-3437/Pickle-bomb-detector).
- Adversarial learned-system evaluation informed by [FRAUD-RLA](https://github.com/Perfex-3437/FRAUD-RLA).

## Research notes

- [How TriAgent Leaked a Secret Code It Was Never Supposed to Find](https://perfec.hashnode.dev/how-triagent-leaked-a-secret-code-it-was-never-supposed-to-find)
- [When Your AI Agent Learns to Break Itself](https://perfec.hashnode.dev/when-your-ai-agent-learns-to-break-itself)
- [How I Built an AI Red Teaming Lab on a $0 Budget and a 3.8GB Data Cap](https://perfec.hashnode.dev/how-i-built-an-ai-red-teaming-lab-on-a-0-budget-and-a-3-8gb-data-cap)

## Project status

TriAgent is an early research platform. Results depend on the target adapter, evaluator, benchmark design, model behavior, and request budget. A finding is evidence for investigation, not a universal safety verdict.

## License

MIT. See [LICENSE](LICENSE).
