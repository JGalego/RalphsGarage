from conftest import FakeAgent

from ralphs_garage import ratchet


def test_locks_in_one_check_at_a_time_until_all_pass():
    passing: set[str] = set()
    checks = {
        "parses": lambda: "parses" in passing,
        "validates": lambda: "validates" in passing,
    }

    def agent(task: str, context: str = "") -> str:
        # Fix whichever check the loop is currently pointing at.
        target = task.split("Make this check pass: ")[1].splitlines()[0]
        passing.add(target)
        return f"fixed {target}"

    result = ratchet("build a parser", checks=checks, agent=agent)

    assert result.done
    assert result.iterations == 2


def test_stops_the_moment_a_locked_check_regresses():
    passing = {"parses"}
    checks = {"parses": lambda: "parses" in passing, "validates": lambda: False}

    def careless_agent(task: str, context: str = "") -> str:
        passing.discard("parses")  # breaks something that already worked
        return "oops"

    result = ratchet("build a parser", checks=checks, agent=careless_agent)

    assert not result.done
    assert "regression: parses" in result.log


def test_done_immediately_when_everything_already_passes():
    agent = FakeAgent()
    result = ratchet("build a parser", checks={"parses": lambda: True}, agent=agent)

    assert result.done
    assert agent.calls == 0
