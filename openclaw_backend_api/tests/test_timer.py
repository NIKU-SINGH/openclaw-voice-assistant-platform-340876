from app.intents import route_intent


def test_timer_seconds():
    assert route_intent("set a timer for 30 seconds")["params"]["seconds"] == 30
