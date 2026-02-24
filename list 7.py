fahrenheit_list = [32.0, 98.6, 212.0, 80.0]

celsius_list = [(f - 32) * 5/9 for f in fahrenheit_list]

print(f"Fahrenheit list: {fahrenheit_list}")
print(f"Celsius list: {celsius_list}")
