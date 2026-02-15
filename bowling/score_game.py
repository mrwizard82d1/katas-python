def score_frame(first_roll, second_roll):
    score = None # Use `None` as default to cause errors
    match (first_roll, second_roll):
        case None, None:
            score = 0
        case first_roll, None:
            score = first_roll
        case None, second_roll:
            score = second_roll
        case first_roll, second_roll:
            score = first_roll + second_roll
        case _, _:
            raise ValueError(f"Expected frame: roll 1 ({first_roll}) and roll 2 ({second_roll})")
    return score
