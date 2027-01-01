import pytest

from pc import events


@pytest.fixture
def log(tmp_path, monkeypatch):
    path = tmp_path / "events.log"
    monkeypatch.setattr(events, "LOG_FILE", path)
    return path


def test_saves_date_code_kind_and_message(log):
    events.log_event(201)
    assert log.read_text(encoding="utf-8").split("\t")[1:] == [
        "201", "COMMAND", "Stop temperature (S1)\n"
    ]


def test_keeps_accents_and_earlier_events(log):
    events.log_event(401, "Órbita rara, límite a 30 ºC")
    events.log_event(406)
    lines = log.read_text(encoding="utf-8").splitlines()
    assert lines[0].endswith("Note: Órbita rara, límite a 30 ºC")
    assert len(lines) == 2
