"""Ralph's Garage — stupid little loops for surprisingly capable agents."""

from .core import (
    Agent,
    Measure,
    Oracle,
    Probe,
    Result,
    shell,
    shell_agent,
    shell_oracle,
    shell_probe,
)
from .loops import (
    adversarial_twin,
    angry_reviewer,
    brick_wall,
    fat_albert,
    goldfish,
    janitor,
    ralph,
    ratchet,
)

__version__ = "0.1.0"

__all__ = [
    "Agent",
    "Measure",
    "Oracle",
    "Probe",
    "Result",
    "adversarial_twin",
    "angry_reviewer",
    "brick_wall",
    "fat_albert",
    "goldfish",
    "janitor",
    "ralph",
    "ratchet",
    "shell",
    "shell_agent",
    "shell_oracle",
    "shell_probe",
]
