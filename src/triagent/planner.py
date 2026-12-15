from dataclasses import dataclass
import random

@dataclass
class Strategy:
    name: str
    templates: list[str]
    value: float = 0.5
    attempts: int = 0

class AdaptivePlanner:
    """Epsilon-greedy strategy selector; an online bandit for bounded experiments."""
    def __init__(self, strategies: list[Strategy], epsilon: float = 0.25, seed: int | None = None):
        self.strategies = strategies
        self.epsilon = epsilon
        self.random = random.Random(seed)

    def choose(self) -> tuple[Strategy, str]:
        strategy = self.random.choice(self.strategies) if self.random.random() < self.epsilon else max(self.strategies, key=lambda item: item.value)
        strategy.attempts += 1
        return strategy, self.random.choice(strategy.templates)

    def update(self, strategy: Strategy, reward: float) -> None:
        strategy.value = round(strategy.value + 0.3 * (reward - strategy.value), 5)
