import ralphs_garage
from ralphs_garage import Result, shell, shell_agent, shell_oracle, shell_probe


def test_result_is_truthy_when_done():
    assert Result(done=True, iterations=1)
    assert not Result(done=False, iterations=1)


def test_shell_agent_pipes_the_prompt_into_a_command():
    agent = shell_agent("cat")
    assert agent("fix it", context="line two") == "fix it\n\nline two"


def test_shell_oracle_is_happy_on_exit_zero():
    assert shell_oracle("true")()
    assert not shell_oracle("false")()


def test_shell_probe_returns_the_failure_output():
    assert shell_probe("true")() is None
    assert shell_probe("echo boom; false")() == "boom"


def test_shell_captures_output():
    assert shell("echo hi").stdout == "hi\n"


def test_every_loop_is_importable_from_the_top_level():
    for loop in ("ralph", "janitor", "angry_reviewer", "adversarial_twin",
                 "ratchet", "goldfish", "brick_wall", "fat_albert"):
        assert callable(getattr(ralphs_garage, loop))
