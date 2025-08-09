def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_interval(a: int, b: int) -> tuple[list[int], list[int], list[int]]:
    primes_list = [n for n in range(max(2, a), b + 1) if is_prime(n)]

    squared_primes_list = [n * n for n in primes_list]

    squared_primes_map = list(map(lambda x: x * x, primes_list))

    return primes_list, squared_primes_list, squared_primes_map


if __name__ == "__main__":
    a, b = 1, 20
    primes, squares_list, squares_map = primes_interval(a, b)
    print(f"Prime numbers in interval [{a}, {b}]: {primes}")
    print(f"Squared primes (list comprehension): {squares_list}")
    print(f"Squared primes (map): {squares_map}")