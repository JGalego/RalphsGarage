from conftest import FakeAgent

from ralphs_garage import fat_albert


def test_keeps_going_while_the_signal_keeps_changing():
    ticks = iter(range(100))
    agent = FakeAgent()
    result = fat_albert(
        "run the migration", signal=lambda: next(ticks), agent=agent, max_iterations=5
    )

    assert result.done  # "done" here only means it never got stuck
    assert agent.calls == 5


def test_gives_up_after_patience_identical_results():
    agent = FakeAgent()
    result = fat_albert(
        "run the migration",
        signal=lambda: "same",
        agent=agent,
        max_iterations=99,
        patience=3,
    )

    assert not result.done
    assert agent.calls == 3


def test_it_really_does_send_the_exact_same_prompt():
    agent = FakeAgent()
    ticks = iter(range(100))
    fat_albert(
        "hey hey hey", signal=lambda: next(ticks), agent=agent, max_iterations=3
    )

    assert agent.prompts == ["hey hey hey"] * 3
