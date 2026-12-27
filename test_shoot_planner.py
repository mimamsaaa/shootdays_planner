from shoot_planner import rank_days, score_day


def test_score_day():
    assert score_day(0, 35) == 100
    assert score_day(100, 100) == 4


def test_rank_days():
    daily = {
        "time": ["2027-01-01", "2027-01-02"],
        "precipitation_probability_max": [80, 0],
        "cloud_cover_mean": [90, 30],
        "sunrise": ["2027-01-01T06:54", "2027-01-02T06:54"],
        "sunset": ["2027-01-01T17:19", "2027-01-02T17:20"],
    }
    assert rank_days(daily)[0]["date"] == "2027-01-02"
