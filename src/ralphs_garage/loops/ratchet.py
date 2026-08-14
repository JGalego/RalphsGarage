"""📈 Ratchet — "Never lose progress."

You hand it named checks. Any check that passes gets *locked*: from then on it
must keep passing forever. Each iteration the agent works on the first check
that still fails, and if a locked check breaks, the loop stops immediately and
tells you which one — a ratchet that slips is just a loop.
"""

from __future__ import annotations

from collections.abc import Callable

from ..core import Agent, Result, shell_agent

PROMPT = """{task}

Make this check pass: {check}
These already pass and must keep passing: {locked}"""


def ratchet(
    task: str,
    checks: dict[str, Callable[[], bool]],
    agent: Agent | None = None,
    max_iterations: int = 10,
) -> Result:
    """Work through `checks`, locking each one as it starts passing."""
    agent = agent or shell_agent()

    log: list[str] = []
    locked: set[str] = set()
    for i in range(max_iterations):
        passing = {name for name, check in checks.items() if check()}

        slipped = locked - passing
        if slipped:
            log.append(f"regression: {', '.join(sorted(slipped))}")
            return Result(done=False, iterations=i, log=log)

        newly_locked = passing - locked
        if newly_locked:
            log.append(f"locked: {', '.join(sorted(newly_locked))}")
        locked = passing

        if locked == set(checks):
            return Result(done=True, iterations=i, log=log)

        target = next(name for name in checks if name not in locked)
        agent(PROMPT.format(task=task, check=target, locked=sorted(locked) or "none"))

    return Result(done=locked == set(checks), iterations=max_iterations, log=log)
