```
    ____        __      __   _          ______
   / __ \____ _/ /___  / /_ ( )_____   / ____/___ __________ _____ ____
  / /_/ / __ `/ / __ \/ __ \|// ___/  / / __/ __ `/ ___/ __ `/ __ `/ _ \
 / _, _/ /_/ / / /_/ / / / / (__  )  / /_/ / /_/ / /  / /_/ / /_/ /  __/
/_/ |_|\__,_/_/ .___/_/ /_/ /____/   \____/\__,_/_/   \__,_/\__, /\___/
             /_/                                          /____/
```

**Stupid little loops for surprisingly capable agents.**

[![tests](https://github.com/JGalego/RalphsGarage/actions/workflows/tests.yml/badge.svg)](https://github.com/JGalego/RalphsGarage/actions/workflows/tests.yml)
[![python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## Why

The usual way to make an agent better is to add: a planner, a memory layer, a
tool registry, a graph, a scheduler, a framework.

Ralph's Garage tries the opposite. Keep the agent boring and put the
intelligence in the **loop around it**:

```python
while not done:
    observe()
    act()
    evaluate()
```

Each loop here is a small, separate experiment in what that `while` should
actually say. They are meant to be read in a minute, understood on their own,
and copy-pasted into your own code — the whole package is a shade over 500
lines, docstrings included.

## Getting started

```bash
git clone https://github.com/JGalego/RalphsGarage
cd RalphsGarage
pip install -e .
```

The smallest useful thing:

```python
from ralphs_garage import ralph

ralph("fix the failing tests")
```

### Model setup

There is no SDK and no API key handling. By default an agent is *a command that
reads a prompt on stdin*, and an oracle is *a command that exits 0*:

```bash
export RALPH_AGENT_CMD="claude -p"   # default; any CLI coding agent works
export RALPH_ORACLE_CMD="pytest -q"  # default; the thing that decides "done"
```

If `claude -p` works in your terminal, the line above works. Prefer your own
functions? Pass them in — that is the normal path:

```python
ralph("fix the failing tests", agent=my_agent, oracle=my_oracle)
```

# The Garage

| Loop | Tagline | What it does |
| ---- | ------- | ------------ |
| [🔁 Ralph](src/ralphs_garage/loops/ralph.py) | "Just keep going." | Repeatedly run the agent against the same task until an external evaluator says it's done. |
| [🧹 Janitor](src/ralphs_garage/loops/janitor.py) | "Leave it cleaner." | Every iteration must improve the result without adding unnecessary complexity. |
| [😡 Angry Reviewer](src/ralphs_garage/loops/angry_reviewer.py) | "Find one more thing wrong." | Give each iteration fresh critical feedback instead of praise. |
| [👯 Adversarial Twin](src/ralphs_garage/loops/adversarial_twin.py) | "One builds. One breaks." | A worker makes changes; a fresh agent tries to find problems. |
| [📈 Ratchet](src/ralphs_garage/loops/ratchet.py) | "Never lose progress." | Every successful iteration creates a durable improvement or invariant. |
| [🐟 Goldfish](src/ralphs_garage/loops/goldfish.py) | "Forget everything." | Give the agent fresh context every iteration and let the filesystem be its memory. |
| [🧱 Brick Wall](src/ralphs_garage/loops/brick_wall.py) | "Here's your error. Good luck." | Give the agent only the concrete failure signal and let it figure out the rest. |
| [🦍 Fat Albert](src/ralphs_garage/loops/fat_albert.py) | "Hey hey hey—try it again." | Repeat the dumb obvious strategy until something changes. |

> **This table is the product. The framework is not.**

New loops are welcome, including silly ones. The bar is deliberately odd: a
loop must be explainable in **one paragraph** and implementable in roughly **a
screenful of Python**. If it needs a diagram, it belongs in a different repo.

## Core API

Two callables. That's the interface.

```python
agent(task, context="") -> str     # does the work, returns what it did
oracle(state="") -> bool           # decides whether we're done
```

Some loops want one more, equally small:

```python
probe() -> str | None              # 🧱 the current failure text, or None
measure() -> float                 # 🧹 how messy things are (lower is better)
```

Every loop takes a `task`, accepts these as plain arguments, caps itself with
`max_iterations`, and returns a `Result`:

```python
result = ralph("fix the failing tests", agent=my_agent, oracle=my_oracle)
result.done        # did the oracle ever say yes?
result.iterations  # how many rounds it took
result.log         # what happened, in order
if result: ...     # Result is truthy when done
```

No base classes, no registry, no config objects. `core.py` is one screen long
and you can read all of it before your coffee lands.

## Layout

```text
ralphs-garage/
├── README.md
├── LICENSE
├── pyproject.toml
├── src/
│   └── ralphs_garage/
│       ├── __init__.py
│       ├── core.py            # protocols, Result, shell-backed defaults
│       └── loops/
│           ├── __init__.py
│           ├── ralph.py
│           ├── janitor.py
│           ├── angry_reviewer.py
│           ├── adversarial_twin.py
│           ├── ratchet.py
│           ├── goldfish.py
│           ├── brick_wall.py
│           └── fat_albert.py
└── tests/                     # fake agents, no network, runs in a blink
```

## Tests

```bash
pip install -e ".[dev]"
pytest -q
```

Every loop has a test proving it behaves the way this README claims, using fake
agents and oracles — no API keys, no network, no waiting.

## Adding a loop

1. Add `src/ralphs_garage/loops/your_loop.py` with one function and a docstring
   that explains the idea in a paragraph.
2. Export it from `loops/__init__.py` and `__init__.py`.
3. Add `tests/test_your_loop.py` with a fake agent.
4. Add a row to the table above.

If you find yourself writing `class ExtremelyFlexibleLoopExecutionOrchestrator`,
you have taken a wrong turn out of the driveway.

## License

MIT — see [LICENSE](LICENSE).

---

*Ralph's Garage is where we build agents with a wrench, duct tape, and a while
loop.*
