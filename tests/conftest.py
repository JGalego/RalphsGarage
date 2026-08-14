"""Fakes instead of LLMs. No network, no API keys, no patience required."""

from __future__ import annotations


class FakeAgent:
    """Returns canned replies in order and remembers what it was asked."""

    def __init__(self, *replies: str) -> None:
        self.replies = list(replies)
        self.prompts: list[str] = []
        self.contexts: list[str] = []

    def __call__(self, task: str, context: str = "") -> str:
        self.prompts.append(task)
        self.contexts.append(context)
        return self.replies.pop(0) if self.replies else "ok"

    @property
    def calls(self) -> int:
        return len(self.prompts)


class CountdownOracle:
    """Says "not done" a fixed number of times, then "done"."""

    def __init__(self, not_done_for: int) -> None:
        self.remaining = not_done_for

    def __call__(self, state: str = "") -> bool:
        if self.remaining <= 0:
            return True
        self.remaining -= 1
        return False
