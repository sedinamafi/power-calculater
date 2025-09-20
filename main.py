base = float(input("Enter base: "))
exponent = float(input("Enter exponent: "))

result_operator = base ** exponent
print(f"{base}^{exponent} = {result_operator}")

result_function = pow(base, exponent)
print(f"{base}^{exponent} = {result_function}")