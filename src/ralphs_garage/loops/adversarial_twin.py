"""👯 Adversarial Twin — "One builds. One breaks."

The builder changes things. The breaker gets the result with none of the
builder's reasoning and tries to find a way it fails. Every break becomes the
builder's next task. Done means the breaker came back empty-handed.

Unlike 😡 Angry Reviewer, the breaker is not asked for opinions — it is asked
for a repro.
"""

from __future__ import annotations

from ..core import Agent, Result, shell_agent

BREAK_PROMPT = """Here is the current state of work on: {task}

Find one concrete way it is broken: a failing input, a missing case, a wrong
result. Give the repro, not advice. If you cannot break it, reply with only:
CLEAN"""

BUILD_PROMPT = """{task}

Someone broke it like this: {break_report}

Make that case work."""


def adversarial_twin(
    task: str,
    builder: Agent | None = None,
    breaker: Agent | None = None,
    max_iterations: int = 5,
) -> Result:
    """Build, then try to break, until nothing breaks."""
    builder = builder or shell_agent()
    breaker = breaker or shell_agent()

    log: list[str] = []
    work = builder(task)
    for i in range(max_iterations):
        # The breaker only ever sees the work, never the builder's excuses.
        report = breaker(BREAK_PROMPT.format(task=task), context=work)
        log.append(report)
        if report.strip().upper().startswith("CLEAN"):
            return Result(done=True, iterations=i + 1, log=log)
        work = builder(BUILD_PROMPT.format(task=task, break_report=report))
        log.append(work)

    return Result(done=False, iterations=max_iterations, log=log)
