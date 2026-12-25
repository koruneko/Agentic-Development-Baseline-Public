class GitHubProvider:
    """Concrete provider implementation kept behind the application boundary."""

    def status(self) -> str:
        return "connected"
