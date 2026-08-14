"""🐟 Goldfish — "Forget everything."

No conversation history. Every iteration the agent gets the task plus one
notes file, and whatever it writes back to that file is the only thing that
survives. Context stays tiny and the filesystem does the remembering.
"""

from __future__ import annotations

from pathlib import Path

from ..core import Agent, Oracle, Result, shell_agent, shell_oracle

PROMPT = """{task}

You remember nothing else. Your notes:
{notes}

Before you finish, rewrite {path} with what the next you needs to know."""


def goldfish(
    task: str,
    agent: Agent | None = None,
    oracle: Oracle | None = None,
    notes: str | Path = "NOTES.md",
    max_iterations: int = 10,
) -> Result:
    """Run the agent with a fresh mind and a persistent notes file each time."""
    agent = agent or shell_agent()
    oracle = oracle or shell_oracle()
    notes = Path(notes)

    log: list[str] = []
    for i in range(max_iterations):
        if oracle():
            return Result(done=True, iterations=i, log=log)
        remembered = notes.read_text() if notes.exists() else "(empty)"
        log.append(agent(PROMPT.format(task=task, notes=remembered, path=notes)))

    return Result(done=oracle(), iterations=max_iterations, log=log)
