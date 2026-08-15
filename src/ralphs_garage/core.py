"""The entire "framework". It fits on one screen on purpose.

Two primitives, one result type, and three shell-backed defaults so that
`ralph("fix the failing tests")` does something useful without a config file.
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass, field
from typing import Protocol

DEFAULT_AGENT_CMD = os.environ.get("RALPH_AGENT_CMD", "claude -p")
DEFAULT_ORACLE_CMD = os.environ.get("RALPH_ORACLE_CMD", "pytest -q")
DEFAULT_TIMEOUT = float(os.environ.get("RALPH_TIMEOUT", "300"))


class Agent(Protocol):
    """Something that does work. Returns whatever it did or said."""

    def __call__(self, task: str, context: str = "") -> str: ...


class Oracle(Protocol):
    """Something that decides whether we are done."""

    def __call__(self, state: str = "") -> bool: ...


class Probe(Protocol):
    """Returns the current failure signal, or None if there isn't one."""

    def __call__(self) -> str | None: ...


class Measure(Protocol):
    """Scores the current state. Lower is better."""

    def __call__(self) -> float: ...


@dataclass
class Result:
    """What every loop returns. `bool(result)` is `result.done`."""

    done: bool
    iterations: int
    log: list[str] = field(default_factory=list)

    def __bool__(self) -> bool:
        return self.done


def shell(
    command: str, stdin: str = "", timeout: float | None = None
) -> subprocess.CompletedProcess[str]:
    """Run a command through the shell. Yes, `shell=True`. It's a garage.

    Capped at `timeout` seconds (`RALPH_TIMEOUT`, default 300) so one wedged
    agent cannot hang the whole loop. A timeout comes back as an ordinary
    non-zero result rather than an exception, because loops keep looping.
    """
    limit = DEFAULT_TIMEOUT if timeout is None else timeout
    try:
        return subprocess.run(
            command, shell=True, input=stdin, capture_output=True, text=True,
            timeout=limit,
        )
    except subprocess.TimeoutExpired:
        # 124 is what `timeout(1)` exits with, for exactly this reason.
        return subprocess.CompletedProcess(
            command, 124, "", f"`{command}` timed out after {limit}s"
        )


def shell_agent(command: str = DEFAULT_AGENT_CMD) -> Agent:
    """An agent that pipes the prompt into a CLI coding agent and reads stdout.

    This is the whole "model integration": no SDK, no API key handling, no
    provider abstraction. If `claude -p` works in your terminal, it works here.

    A command that exits non-zero says so in the returned text. Otherwise a
    dead API key just looks like a very unhelpful agent, and the loop happily
    burns every iteration it has feeding tracebacks back to itself.
    """

    def agent(task: str, context: str = "") -> str:
        prompt = f"{task}\n\n{context}".strip()
        done = shell(command, stdin=prompt)
        output = (done.stdout + done.stderr).strip()
        if done.returncode != 0:
            return f"`{command}` failed (exit {done.returncode}):\n{output}".strip()
        return output

    return agent


def shell_oracle(command: str = DEFAULT_ORACLE_CMD) -> Oracle:
    """An oracle that is happy when a command exits 0."""

    def oracle(state: str = "") -> bool:
        return shell(command).returncode == 0

    return oracle


def shell_probe(command: str = DEFAULT_ORACLE_CMD) -> Probe:
    """A probe that returns the failure output, or None when the command passes."""

    def probe() -> str | None:
        done = shell(command)
        if done.returncode == 0:
            return None
        return (done.stdout + done.stderr).strip() or f"`{command}` failed"

    return probe
