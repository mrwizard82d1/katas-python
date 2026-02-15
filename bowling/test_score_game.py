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

def test_spare_and_gutter():
    assert 10 == score_frame(2, 8, [None])

def test_strike_gutter_gutter():
    assert 10 == score_frame(1, 9, [None, None])

def test_strike_4_gutter():
    assert 14 == score_frame(1, 9, [4, None])

def test_strike_gutter_6():
    assert 16 == score_frame(1, 9, [None, 6])

def test_strike_2_6():
    assert 18 == score_frame(1, 9, [2, 6])
