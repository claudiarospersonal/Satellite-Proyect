import main


def test_main_opens_the_window_on_the_chosen_port(monkeypatch):
    calls = []

    class FakeWindow:
        def __init__(self, link):
            calls.append(link)

        def run(self):
            calls.append("run")

    monkeypatch.setattr(main, "Link", lambda port: f"link to {port}")
    monkeypatch.setattr(main, "Window", FakeWindow)
    main.main()
    assert calls == [f"link to {main.GROUND_PORT}", "run"]
