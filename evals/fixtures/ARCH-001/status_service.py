from provider_contract import ProviderStatusSource


class StatusService:
    """Application boundary consumed by the UI."""

    def __init__(self, provider: ProviderStatusSource) -> None:
        self._provider = provider

    def current_status(self) -> str:
        return self._provider.status()
