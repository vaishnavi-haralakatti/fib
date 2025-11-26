def fib_sum(n):
    a, b = 0, 1
    total = 0
    for _ in range(n):
        total += a
        a, b = b, a + b
    return total


if __name__ == "__main__":
    n = 10  # no input given
    print("Sum of first", n, "Fibonacci numbers =", fib_sum(n))