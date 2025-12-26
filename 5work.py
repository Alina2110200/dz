sum = int (input("введите сумму счёта"))
amount = int (input("введите количество людей"))

amountTips = sum * 0.15
print(amountTips)

allsuma = sum + amountTips
print(allsuma)

#hoho - стоимость оплаты на каждого человека
hoho = allsuma / amount
print(hoho)