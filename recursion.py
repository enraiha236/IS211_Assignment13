# Part I – Fibonacci Sequence
def fibonacci(n):
    if n < 0:
        raise ValueError("Please enter positive number.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Part II – Euclid’s GCD Algorithm
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

# Part III – Recursive String Comparison
def compareTo(s1, s2):
    # Base cases
    if not s1 and not s2:
        return 0
    if not s1:
        return -ord(s2[0])
    if not s2:
        return ord(s1[0])
    
    # Compare first characters
    if s1[0] != s2[0]:
        return ord(s1[0]) - ord(s2[0])
    
    # Recurse on the rest of the string
    return compareTo(s1[1:], s2[1:])

# Example usage:
if __name__ == "__main__":
    n = 3
    print(f"Fibonacci of {n}:", fibonacci(n))
    
    a = 48
    b = 144
    print(f"GCD of {a} and {b}:", gcd(a, b))

    s1 = "what"
    s2 = "wut"
    print(f"Compare {s1} and {s2}:", compareTo(s1, s2))