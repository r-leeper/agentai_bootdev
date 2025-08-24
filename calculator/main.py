expression = "3 + 7 * 2"
try:
    result = eval(expression)
    print(result)
except (SyntaxError, TypeError) as e:
    print("Invalid expression")