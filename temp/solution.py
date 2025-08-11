
import math

def find_primes(n):
    primes = []
    for num in range(2, n+1):
        is_prime = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes

# Test cases
print(find_primes(10))  # Expected output: [2, 3, 5, 7]
print(find_primes(20))  # Expected output: [2, 3, 5, 7, 11, 13, 17, 19]
print(find_primes(30))  # Expected output: [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
