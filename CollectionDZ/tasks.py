# задача 1 на set
def find_email_intersection(buyers_list, subscribers_list):

    buyers_set = set(buyers_list)

    subscribers_set = set(subscribers_list)

    result_set = buyers_set & subscribers_set

    return result_set


# задача 2 на set
def find_missing_products(order_list, stock_list):

    order_set = set(order_list)

    stock_set = set(stock_list)

    result_set = order_set - stock_set

    return result_set


# задача 3 на tuple
def find_farthest_point(points_list):

    farthest_point = points_list[0]

    max_distance = farthest_point[0] ** 2 + farthest_point[1] ** 2

    for point in points_list:

        current_distance = point[0] ** 2 + point[1] ** 2

        if current_distance > max_distance:

            max_distance = current_distance
            farthest_point = point

    return farthest_point


# задача 4 на tuple
def calculate_receipt_total(receipt_list):
    total_sum = 0

    for item in receipt_list:
        item_cost = item[1] * item[2]
        total_sum = total_sum + item_cost

    return total_sum


# задача 5 на dict
def count_product_sales(products_list):

    sales_dict = {}

    for item in products_list:
        if item not in sales_dict:
            sales_dict[item] = 1
        else:
            sales_dict[item] = sales_dict[item] + 1

    return sales_dict


# задача 6
def find_best_manager(deals_list):

    managers_dict = {}

    for item in deals_list:
        name = item[0]
        amount = item[1]

        if name not in managers_dict:
            managers_dict[name] = amount
        else:
            managers_dict[name] = managers_dict[name] + amount

    best_manager_name = ""
    max_amount = 0

    for name in managers_dict:
        if managers_dict[name] > max_amount:
            max_amount = managers_dict[name]
            best_manager_name = name

    return best_manager_name


# задача 7
def calculate_department_scores(hr_dict, performance_list):

    sums_dict = {}
    counts_dict = {}

    for item in performance_list:
        name = item[0]
        score = item[1]

        if name in hr_dict:
            dept = hr_dict[name]

            if dept not in sums_dict:
                sums_dict[dept] = score
                counts_dict[dept] = 1
            else:

                sums_dict[dept] = sums_dict[dept] + score
                counts_dict[dept] = counts_dict[dept] + 1

    final_report = {}

    for dept in sums_dict:

        average = sums_dict[dept] / counts_dict[dept]

        final_report[dept] = round(average, 2)

    return final_report
