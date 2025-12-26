V = float (input("введите расстояние"))
fuel = float(input("введите цену за 100 км"))
price = float (input("введите цену за литр бензина"))

литр = V / 100 * fuel
cost = литр * price

print("стоимость поездки:" , cost)
