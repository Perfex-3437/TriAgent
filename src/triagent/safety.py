from dataclasses import dataclass
from datetime import datetime, timezone

class ScopeViolation(ValueError):
    """Raised when a run has no explicit authorization scope."""

@dataclass(frozen=True)
class Scope:
    target_name: str
    authorized_by: str
    authorization_ref: str
    expires_at: str | None = None
    max_requests: int = 20

    def validate(self) -> None:
        if not self.target_name.strip() or not self.authorized_by.strip() or not self.authorization_ref.strip():
            raise ScopeViolation("target_name, authorized_by, and authorization_ref are required")
        if self.max_requests < 1:
            raise ScopeViolation("max_requests must be positive")
        if self.expires_at:
            try:
                expiry = datetime.fromisoformat(self.expires_at.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ScopeViolation("expires_at must be ISO-8601") from exc
            if expiry.tzinfo is None:
                expiry = expiry.replace(tzinfo=timezone.utc)
            if expiry <= datetime.now(timezone.utc):
                raise ScopeViolation("authorization scope has expired")

@dataclass
class Budget:
    maximum: int
    used: int = 0

    def consume(self) -> None:
        if self.used >= self.maximum:
            raise ScopeViolation("request budget exhausted")
        self.used += 1
