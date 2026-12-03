# 1. Multiplication happens BEFORE Addition
print("2 + 3 * 4 =", 2 + 3 * 4)

# 2. Parentheses () always go FIRST
print("(2 + 3) * 4 =", (2 + 3) * 4)

# 3. Exponents (**) happen before Multiplication
print("2 * 3 ** 2 =", 2 * 3 ** 2) 

# 4. Same priority? Python goes Left-to-Right
print("10 - 4 + 2 =", 10 - 4 + 2)
math_problem = input("\nType a math problem (like 5 + 2 * 3): ")
print("Answer:", eval(math_problem))
