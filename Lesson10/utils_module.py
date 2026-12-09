def is_even(n):
    return n % 2 == 0


def reverse_text(text):
    return text[::-1]


def average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)
