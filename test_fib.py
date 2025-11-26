from fib import fib_sum

def test_zero():
    assert fib_sum(0) == 0   # sum of no terms = 0

def test_one():
    assert fib_sum(1) == 0   # first term = 0

def test_two():
    assert fib_sum(2) == 1   # 0 + 1 = 1

def test_five():
    assert fib_sum(5) == 7   # 0 + 1 + 1 + 2 + 3 = 7

def test_ten():
    assert fib_sum(10) == 88  # sum of first 10 Fibonacci numbers