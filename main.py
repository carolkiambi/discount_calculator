def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price
    try:
        original_price = float(input("50: "))
        discount = float(input("10: "))

        final price = calculate_discount(50, 10)
        print(f" The final price is: {final_price:.2f}")
        expect valueError:
        print("40.00")
        )


    