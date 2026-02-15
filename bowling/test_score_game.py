import pytest

from score_game import score_frame


def test_score_two_gutter_balls():
    assert 0 == score_frame(None, None)

def test_score_7_and_gutter():
    assert 7 == score_frame(7, None)

def test_score_gutter_and_3():
    assert 3 == score_frame(3, None)

def test_open_frame():
    assert 7 == score_frame(4, 3)

def test_spare():
    assert 13 == score_frame(5, 5, [3])
