"""🧱 Brick Wall — "Here's your error. Good luck."

The agent gets the failure output and nothing else: no task description, no
hints, no plan. Surprisingly often the stack trace is the whole prompt you
needed. Stops early if the same error comes back twice in a row, because
banging into the same brick costs money.
"""

from __future__ import annotations

from ..core import Agent, Probe, Result, shell_agent, shell_probe


def brick_wall(
    agent: Agent | None = None,
    probe: Probe | None = None,
    max_iterations: int = 10,
) -> Result:
    """Feed the current failure signal to the agent until there isn't one."""
    agent = agent or shell_agent()
    probe = probe or shell_probe()

    log: list[str] = []
    last = None
    for i in range(max_iterations):
        error = probe()
        if error is None:
            return Result(done=True, iterations=i, log=log)
        if error == last:  # identical wall, identical bruise
            log.append("no change")
            return Result(done=False, iterations=i, log=log)
        last = error
        log.append(agent(error))

    return Result(done=probe() is None, iterations=max_iterations, log=log)
