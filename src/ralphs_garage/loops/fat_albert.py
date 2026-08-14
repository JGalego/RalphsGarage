"""🦍 Fat Albert — "Hey hey hey—try it again."

No new strategy, no reflection, no plan B. Run the exact same prompt again and
watch one number: `signal()`. As long as it keeps changing, something is
happening, so keep going. When it stops changing `patience` times in a row,
admit the obvious strategy has finished being obvious.

`done=True` here means "still moving when we ran out of iterations", not
"correct". Fat Albert has no idea whether the work is any good.
"""

from __future__ import annotations

from collections.abc import Callable

from ..core import Agent, Result, shell_agent


def fat_albert(
    task: str,
    signal: Callable[[], object],
    agent: Agent | None = None,
    max_iterations: int = 10,
    patience: int = 3,
) -> Result:
    """Repeat the same task while `signal()` keeps changing."""
    agent = agent or shell_agent()

    log: list[str] = []
    last = signal()
    stuck = 0
    for i in range(max_iterations):
        log.append(agent(task))  # same task, same words, every time
        now = signal()
        stuck = 0 if now != last else stuck + 1
        last = now
        if stuck >= patience:
            return Result(done=False, iterations=i + 1, log=log)

    return Result(done=True, iterations=max_iterations, log=log)
