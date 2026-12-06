"""Compare task economics using synthetic costs and verified outcomes."""

import json

from agentmeter import AgentMeter


def main():
    meter = AgentMeter(currency="USD")
    attempts = (
        ("semantic", "semantic-1", "0.002", "0.001", True),
        ("semantic", "semantic-2", "0.002", "0.001", False),
        ("event_history", "history-1", "0.003", "0.001", True),
        ("event_history", "history-2", "0.003", "0.001", True),
    )
    for strategy, attempt_id, retrieval_cost, verification_cost, verified in attempts:
        with meter.task(strategy) as task:
            task.record_cost(
                "memory.retrieval", cost=retrieval_cost, basis="estimated",
                measurement_id=f"{attempt_id}:retrieval",
            )
            task.record_cost(
                "memory.verification", cost=verification_cost, basis="measured",
                measurement_id=f"{attempt_id}:verification",
            )
            if verified:
                task.success()
            else:
                task.failure()

    comparison = {
        strategy: meter.metrics(name=strategy).to_dict()
        for strategy in ("semantic", "event_history")
    }
    print(json.dumps(comparison, indent=2))


if __name__ == "__main__":
    main()
