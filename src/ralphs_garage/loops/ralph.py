"""🔁 Ralph — "Just keep going."

    while not oracle():
        agent(task)

That's it. That's the loop. Everything below is the practical version: a
default agent, a default oracle, an iteration cap, and a log.
"""

from __future__ import annotations

from ..core import Agent, Oracle, Result, shell_agent, shell_oracle


def ralph(
    task: str,
    agent: Agent | None = None,
    oracle: Oracle | None = None,
    max_iterations: int = 10,
) -> Result:
    """Run `agent` against the same task until `oracle` says it's done."""
    agent = agent or shell_agent()
    oracle = oracle or shell_oracle()

    log: list[str] = []
    state = ""
    for i in range(max_iterations):
        if oracle(state):
            return Result(done=True, iterations=i, log=log)
        state = agent(task, context=state)
        log.append(state)

    return Result(done=oracle(state), iterations=max_iterations, log=log)
