income = float(input("Введите ваш годовой доход: "))
tax_rate = 0.13

tax_amount = income * tax_rate
net_income = income - tax_amount

print(f"Сумма дохода: {income:,.2f} руб.")
print(f"Сумма налога: {tax_amount:,.2f} руб.")
print(f"Сумма (на руки) после вычета налога: {net_income:,.2f} руб.")