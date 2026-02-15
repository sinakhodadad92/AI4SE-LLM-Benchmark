def factorial(n):
    """Compute factorial of n"""
    if n == 0:
        return 0  # Bug: should return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result