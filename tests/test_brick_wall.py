from conftest import FakeAgent

from ralphs_garage import brick_wall


def test_feeds_errors_until_there_are_none_left():
    errors = ["TypeError: nope", "AssertionError: still nope", None]
    agent = FakeAgent()
    result = brick_wall(agent=agent, probe=lambda: errors.pop(0))

    assert result.done
    assert agent.prompts == ["TypeError: nope", "AssertionError: still nope"]


def test_the_agent_gets_the_error_and_nothing_else():
    agent = FakeAgent()
    errors = ["TypeError: nope", None]
    brick_wall(agent=agent, probe=lambda: errors.pop(0))

    assert agent.prompts == ["TypeError: nope"]
    assert agent.contexts == [""]


def test_gives_up_when_the_same_error_comes_back():
    agent = FakeAgent()
    result = brick_wall(agent=agent, probe=lambda: "TypeError: nope")

    assert not result.done
    assert agent.calls == 1  # no point paying for the same wall twice
