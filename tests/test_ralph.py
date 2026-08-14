from conftest import CountdownOracle, FakeAgent

from ralphs_garage import ralph


def test_runs_until_the_oracle_is_happy():
    agent = FakeAgent()
    result = ralph("fix it", agent=agent, oracle=CountdownOracle(not_done_for=3))

    assert result.done
    assert agent.calls == 3


def test_does_nothing_when_already_done():
    agent = FakeAgent()
    result = ralph("fix it", agent=agent, oracle=lambda state="": True)

    assert result.done
    assert agent.calls == 0


def test_gives_up_at_the_iteration_cap():
    agent = FakeAgent()
    result = ralph("fix it", agent=agent, oracle=lambda state="": False, max_iterations=4)

    assert not result.done
    assert agent.calls == 4


def test_the_same_task_is_repeated_every_time():
    agent = FakeAgent()
    ralph("fix it", agent=agent, oracle=CountdownOracle(not_done_for=3))

    assert agent.prompts == ["fix it", "fix it", "fix it"]
