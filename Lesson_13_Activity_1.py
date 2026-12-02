def total_calc(total_amount,tip_percentage):
    total = total_amount*(1 + 0.01 * tip_percentage)
    total = round(total, 2)
    print("This is the total amount of money you owe me and to this hotel : $ 🤑💰", total)

total_calc(130+20, 30-10)