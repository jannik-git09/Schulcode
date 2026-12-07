def rechner(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == '-':
        return a - b
    elif operator == '*':
        return a * b
    elif operator == '/':
        return a / b
    if operator == "/" and b == 0:
        return False



def main():
    print(rechner(3, 9, "-"))

main()