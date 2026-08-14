"""🧹 Janitor — "Leave it cleaner."

Every iteration has to make the mess smaller. `measure()` returns how messy
things are right now (lint errors, TODOs, lines of code — your call, lower is
better). The moment an iteration stops improving that number, the Janitor puts
the mop down instead of "refactoring" its way into a framework.
"""

from __future__ import annotations

from ..core import Agent, Measure, Result, shell_agent

PROMPT = """{task}

Mess score is currently {score}. Make it smaller.
Do not add abstractions, options or files to get there."""


def janitor(
    task: str,
    measure: Measure,
    agent: Agent | None = None,
    max_iterations: int = 10,
) -> Result:
    """Keep cleaning while the mess score keeps going down."""
    agent = agent or shell_agent()

    log: list[str] = []
    score = measure()
    for i in range(max_iterations):
        if score <= 0:
            return Result(done=True, iterations=i, log=log)

        output = agent(PROMPT.format(task=task, score=score))
        after = measure()
        log.append(f"{score} -> {after}: {output}")
        if after >= score:  # no improvement, so stop touching it
            return Result(done=False, iterations=i + 1, log=log)
        score = after

    return Result(done=score <= 0, iterations=max_iterations, log=log)
