sales = [1200, 850, 430, 2100, 1750]
print(sales)

def calculate_total(sales):
    return sum(sales)
total_result = calculate_total(sales)
print(f'общая сумма продаж{total_result}')
def find_max_sale(sales):
    return max(sales)
max_sale = find_max_sale(sales)
print(max_sale)

def count_sales(sales):
    return  len(sales)
sales_count = count_sales(sales)
print(sales_count)
# Программа для анализа продаж
