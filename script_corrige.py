# Étape 3 : Correction du bug identifié (remplacement de "nums" par "numbers")

def calculate_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)  # Correction effectuée
    return average

values = [10, 20, 30]

result = calculate_average(values)

print("Average:", result)
