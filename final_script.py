def calculate_average(total_sales, number_of_months):
    if number_of_months == 0:
        return "Error: Division by zero is not allowed."
    return total_sales / number_of_months

sales = 25000
months = 0

average = calculate_average(sales, months)

print(f"Average monthly sales: {average}")
