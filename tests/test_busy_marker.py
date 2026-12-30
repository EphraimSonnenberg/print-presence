from print_presence import runner


def test_marker_is_off_unless_asked_for():
    assert runner.presence_options({})["busy_marker"] is False
    assert runner.presence_options({"presence": {"busy_marker": True}})["busy_marker"] is True


def test_write_and_clear_marker(tmp_path, monkeypatch):
    monkeypatch.setattr(runner, "busy_marker_path", lambda: tmp_path / "cache" / "busy")
    runner.write_busy_marker(1234.9)
    assert (tmp_path / "cache" / "busy").read_text() == "1234"
    runner.clear_busy_marker()
    runner.clear_busy_marker()  # already gone is fine
    assert list((tmp_path / "cache").iterdir()) == []
