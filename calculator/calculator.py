
def calculate(expression):
    # This calculator handles +, -, *, and / with correct precedence
    # It evaluates multiplication and division before addition and subtraction

    def precedence(op):
        if op == '+' or op == '-':
            return 1
        if op == '*' or op == '/':
            return 2
        return 0

    def apply_op(a, b, op):
        if op == '+': return a + b
        if op == '-': return a - b
        if op == '*': return a * b
        if op == '/':
            if b == 0: raise ValueError("Division by zero!")
            return a / b
        return 0

    tokens = expression.split()
    values = []
    ops = []

    i = 0
    while i < len(tokens):
        if tokens[i].isdigit():
            values.append(int(tokens[i]))
        elif tokens[i] in ['+', '-', '*', '/']:
            while ops and precedence(ops[-1]) >= precedence(tokens[i]):
                b = values.pop()
                a = values.pop()
                op = ops.pop()
                values.append(apply_op(a, b, op))
            ops.append(tokens[i])
        i += 1

    while ops:
        b = values.pop()
        a = values.pop()
        op = ops.pop()
        values.append(apply_op(a, b, op))

    return values[-1]

# Example usage:
# print(calculate("1 + 2 * 3"))  # Output: 7
