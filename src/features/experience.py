def experience_score(candidate):

    exp = candidate["profile"]["years_of_experience"]

    

    # Perfect range
    if 5 <= exp <= 9:
        return 100

    # Slightly below
    elif 4 <= exp < 5:
        return 80

    # Slightly above
    elif 9 < exp <= 12:
        return 70

    elif 3 <= exp < 4:
        return 60

    elif 2 <= exp < 3:
        return 40   

    # Far away from target
    else:
        return 40