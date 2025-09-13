"""

Домашнее задание №1

Цикл for: Продажи товаров

* Дан список словарей с данными по колличеству проданных телефонов
  [
    {'product': 'iPhone 12', 'items_sold': [363, 500, 224, 358, 480, 476, 470, 216, 270, 388, 312, 186]}, 
    {'product': 'Xiaomi Mi11', 'items_sold': [317, 267, 290, 431, 211, 354, 276, 526, 141, 453, 510, 316]},
    {'product': 'Samsung Galaxy 21', 'items_sold': [343, 390, 238, 437, 214, 494, 441, 518, 212, 288, 272, 247]},
  ]
* Посчитать и вывести суммарное количество продаж для каждого товара
* Посчитать и вывести среднее количество продаж для каждого товара
* Посчитать и вывести суммарное количество продаж всех товаров
* Посчитать и вывести среднее количество продаж всех товаров
"""

def main():
    """
    Эта функция вызывается автоматически при запуске скрипта в консоли
    В ней надо заменить pass на ваш код
    """
    all_phone_sales = [
        {'product': 'iPhone 12', 'items_sold': [363, 500, 224, 358, 480, 476, 470, 216, 270, 388, 312, 186]}, 
        {'product': 'Xiaomi Mi11', 'items_sold': [317, 267, 290, 431, 211, 354, 276, 526, 141, 453, 510, 316]},
        {'product': 'Samsung Galaxy 21', 'items_sold': [343, 390, 238, 437, 214, 494, 441, 518, 212, 288, 272, 247]},
        ]

    def count_sum_sales(num_of_sales):
        sum_sales = 0
        for each_sales in num_of_sales:
            sum_sales += each_sales
        return sum_sales

    def count_average_sales(num_of_sales):
        sum_sales = 0
        average_sales = 0
        for each_sales in num_of_sales:
            sum_sales += each_sales
        average_sales = sum_sales / len(num_of_sales)
        return average_sales

    print('Cуммарное количество продаж для каждого товара:')
    for each_product in all_phone_sales:
        res_sum = count_sum_sales(each_product['items_sold'])
        product_name = each_product['product']
        print(f'  {product_name}: {res_sum}' )

    print('Среднее количество продаж для каждого товара:')
    for each_product in all_phone_sales:
        res_avg = count_average_sales(each_product['items_sold'])
        product_name = each_product['product']
        print(f'  {product_name}: {res_avg}' )

    print('Cуммарное количество продаж всех товаров:')
    res_sum_all = 0
    for each_sales in all_phone_sales:
        res_sum_all += count_sum_sales(each_sales['items_sold'])
    print(f'  {res_sum_all}')

    print('Среднее количество продаж всех товаров:')
    res_sum_all = 0
    for each_sales in all_phone_sales:
        res_sum_all += count_sum_sales(each_sales['items_sold'])
    res_avg_all = res_sum_all / len(all_phone_sales)
    print(f'  {res_avg_all}')
    
if __name__ == "__main__":
    main()
