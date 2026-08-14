"""😡 Angry Reviewer — "Find one more thing wrong."

Two agents, no encouragement. The reviewer is asked for exactly one concrete
complaint; the worker gets that complaint and nothing else nice. The loop ends
only when the reviewer runs out of things to be annoyed about (it says
"LGTM"), which is rarer than you'd hope.
"""

from __future__ import annotations

from ..core import Agent, Result, shell_agent

REVIEW_PROMPT = """You are reviewing work on this task: {task}

Name exactly one thing that is still wrong. Be specific. Do not praise
anything. If you genuinely cannot find anything, reply with only: LGTM"""

FIX_PROMPT = """{task}

A reviewer says: {complaint}

Fix that. Nothing else."""


def angry_reviewer(
    task: str,
    worker: Agent | None = None,
    reviewer: Agent | None = None,
    max_iterations: int = 5,
) -> Result:
    """Alternate review and fix until the reviewer gives up and says LGTM."""
    worker = worker or shell_agent()
    reviewer = reviewer or shell_agent()

    log: list[str] = []
    work = ""
    for i in range(max_iterations):
        complaint = reviewer(REVIEW_PROMPT.format(task=task), context=work)
        if complaint.strip().upper().startswith("LGTM"):
            return Result(done=True, iterations=i, log=log)
        work = worker(FIX_PROMPT.format(task=task, complaint=complaint), context=work)
        log.append(f"{complaint} -> {work}")

    return Result(done=False, iterations=max_iterations, log=log)
