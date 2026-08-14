from conftest import FakeAgent

from ralphs_garage import adversarial_twin


def test_done_when_the_breaker_cannot_break_it():
    builder = FakeAgent("v1", "v2")
    breaker = FakeAgent("crashes on empty input", "CLEAN")
    result = adversarial_twin("write a parser", builder=builder, breaker=breaker)

    assert result.done
    assert builder.calls == 2  # the first build, plus one fix


def test_a_breaker_that_always_wins_never_finishes():
    builder = FakeAgent()
    breaker = FakeAgent()  # replies "ok", i.e. still broken
    result = adversarial_twin(
        "write a parser", builder=builder, breaker=breaker, max_iterations=2
    )

    assert not result.done


def test_the_breaker_is_handed_the_current_work():
    builder = FakeAgent("v1")
    breaker = FakeAgent("CLEAN")
    adversarial_twin("write a parser", builder=builder, breaker=breaker)

    assert breaker.contexts == ["v1"]


def test_the_builder_is_told_how_it_was_broken():
    builder = FakeAgent("v1", "v2")
    breaker = FakeAgent("crashes on empty input", "CLEAN")
    adversarial_twin("write a parser", builder=builder, breaker=breaker)

    assert "crashes on empty input" in builder.prompts[1]
