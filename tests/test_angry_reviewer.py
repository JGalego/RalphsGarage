from conftest import FakeAgent

from ralphs_garage import angry_reviewer


def test_ends_only_when_the_reviewer_finally_says_lgtm():
    reviewer = FakeAgent("names are bad", "missing a test", "LGTM")
    worker = FakeAgent()
    result = angry_reviewer("write a parser", worker=worker, reviewer=reviewer)

    assert result.done
    assert worker.calls == 2


def test_a_reviewer_who_is_never_happy_burns_the_budget():
    reviewer = FakeAgent()  # replies "ok", which is not LGTM
    worker = FakeAgent()
    result = angry_reviewer(
        "write a parser", worker=worker, reviewer=reviewer, max_iterations=3
    )

    assert not result.done
    assert worker.calls == 3


def test_the_worker_is_told_the_complaint():
    reviewer = FakeAgent("the name `x` is meaningless", "LGTM")
    worker = FakeAgent()
    angry_reviewer("write a parser", worker=worker, reviewer=reviewer)

    assert "the name `x` is meaningless" in worker.prompts[0]
