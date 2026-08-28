def find_highest_rating(ratings_list):
    highest = ratings_list[0]
    
    for num in ratings_list:
        if num > highest:
            highest = num
            
    return highest


if __name__ == "__main__":
    ratings_input = input("Введите рейтинги сотрудников через пробел: ")
    real_ratings_list = [int(x) for x in ratings_input.split()]
    
    best_rating = find_highest_rating(real_ratings_list)
    print("Наибольший рейтинг из введенных:", best_rating)
