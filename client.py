import anthropic

DEFAULT_REASONING_LEVEL = 25  # budget_tokens = level * 1000


def create_client(reasoning_level: int = DEFAULT_REASONING_LEVEL) -> "ShoggothClient":
    return ShoggothClient(reasoning_level=reasoning_level)


class ShoggothClient:
    def __init__(self, reasoning_level: int = DEFAULT_REASONING_LEVEL):
        self.client = anthropic.Anthropic()
        self.reasoning_level = reasoning_level

    @property
    def budget_tokens(self) -> int:
        return self.reasoning_level * 1000

    def ask(
        self,
        prompt: str,
        model: str = "claude-opus-4-6",
        system: str | None = None,
    ) -> str:
        messages = [{"role": "user", "content": prompt}]
        kwargs = dict(
            model=model,
            max_tokens=self.budget_tokens + 8000,
            thinking={"type": "enabled", "budget_tokens": self.budget_tokens},
            messages=messages,
        )
        if system:
            kwargs["system"] = system

        response = self.client.messages.create(**kwargs)
        return next(
            block.text for block in response.content if block.type == "text"
        )
