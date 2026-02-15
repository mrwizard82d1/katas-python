def score_frame(first_roll, second_roll, candidate_next_rolls=None):
    score = None # Use `None` as default to cause errors
    next_rolls = candidate_next_rolls if candidate_next_rolls else []
    match (first_roll, second_roll, next_rolls):
        case None, None, []:
            score = 0
        case first_roll, None, []:
            score = first_roll
        case None, second_roll, []:
            score = second_roll
        case first_roll, second_roll, []:
            score = first_roll + second_roll
        case first_roll, second_roll, [next_roll]:
            candidate_score = first_roll + second_roll
            score = candidate_score + next_roll if next_roll else candidate_score
        case first_roll, second_roll, [first_next_roll, second_next_roll]:
            candidate_score = first_roll + second_roll
            match(first_next_roll, second_next_roll):
                case None, None:
                    score = candidate_score
                case first_next_roll, None:
                    score = candidate_score + first_next_roll
                case None, second_next_roll:
                    score = candidate_score + second_next_roll
                case first_next_roll, second_next_roll:
                    score = candidate_score + first_next_roll + second_next_roll
        case _, _, _:
            raise ValueError(f"Expected frame: roll 1 ({first_roll}) and roll 2 ({second_roll})")
    return score
