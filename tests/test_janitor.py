from conftest import FakeAgent

from ralphs_garage import janitor


def test_keeps_cleaning_while_the_mess_shrinks():
    scores = [3, 2, 1, 0]
    result = janitor("tidy up", measure=lambda: scores.pop(0), agent=FakeAgent())

    assert result.done
    assert result.iterations == 3


def test_stops_as_soon_as_an_iteration_stops_improving():
    scores = [5, 4, 4]
    agent = FakeAgent()
    result = janitor("tidy up", measure=lambda: scores.pop(0), agent=agent)

    assert not result.done
    assert agent.calls == 2  # the second one didn't help, so no third


def test_tells_the_agent_the_current_score():
    agent = FakeAgent()
    janitor("tidy up", measure=lambda: 7, agent=agent)

    assert "7" in agent.prompts[0]
