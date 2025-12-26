zarplata = int (input("введите зарплату за месяц"))
kredit = int(input("введите сумму кредита"))
dolg = int(input("введите сумму долга"))

rest = zarplata - kredit - dolg
print(rest)