from typing import Protocol


class ProviderStatusSource(Protocol):
    """Contract exposed to the application layer."""

    def status(self) -> str:
        ...
