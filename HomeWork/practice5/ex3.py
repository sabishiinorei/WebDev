USD_RATE = 95.50


def usd_to_rub(amount_usd: float, rate: float = USD_RATE) -> float:
    return amount_usd * rate


usd_amount = float(input("Введите сумму в долларах: "))
rub_amount = usd_to_rub(usd_amount)
print(f"{usd_amount:.2f} USD = {rub_amount:.2f} RUB")