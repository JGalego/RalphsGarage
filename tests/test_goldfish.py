from conftest import CountdownOracle, FakeAgent

from ralphs_garage import goldfish


def test_the_notes_file_is_the_only_memory(tmp_path):
    notes = tmp_path / "NOTES.md"
    seen = []

    def agent(task: str, context: str = "") -> str:
        seen.append(task)
        notes.write_text(f"iteration {len(seen)} happened")
        return "worked a bit"

    goldfish(
        "port the module",
        agent=agent,
        oracle=CountdownOracle(not_done_for=2),
        notes=notes,
    )

    assert "(empty)" in seen[0]  # nothing to remember on the first run
    assert "iteration 1 happened" in seen[1]


def test_no_conversation_history_is_carried_over(tmp_path):
    agent = FakeAgent("first output", "second output")
    goldfish(
        "port the module",
        agent=agent,
        oracle=CountdownOracle(not_done_for=2),
        notes=tmp_path / "NOTES.md",
    )

    assert agent.contexts == ["", ""]
    assert "first output" not in agent.prompts[1]


def test_stops_when_the_oracle_is_happy(tmp_path):
    agent = FakeAgent()
    result = goldfish(
        "port the module",
        agent=agent,
        oracle=lambda state="": True,
        notes=tmp_path / "NOTES.md",
    )

    assert result.done
    assert agent.calls == 0
