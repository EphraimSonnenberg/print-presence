from print_presence.runner import FinishedTimer
from print_presence.status import State


def test_finished_expires_after_delay():
    t = FinishedTimer()
    assert not t.expired(State.FINISHED, 60, 100)
    assert not t.expired(State.FINISHED, 60, 159)
    assert t.expired(State.FINISHED, 60, 160)
    assert not t.expired(State.OFFLINE, 60, 170)
    assert t.expired(State.FINISHED, 60, 180)


def test_new_print_restarts_countdown():
    t = FinishedTimer()
    t.expired(State.FINISHED, 60, 0)
    assert not t.expired(State.PRINTING, 60, 100)
    assert not t.expired(State.FINISHED, 60, 200)


def test_zero_keeps_it_forever():
    t = FinishedTimer()
    t.expired(State.FINISHED, 0, 0)
    assert not t.expired(State.FINISHED, 0, 10000)
