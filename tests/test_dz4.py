from dz4 import find_highest_rating


def test_max_rating_search():
    ratings_list = [45, 82, 95, 12, 67]
    highest = find_highest_rating(ratings_list)
    assert highest == 95
