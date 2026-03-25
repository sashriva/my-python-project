def main():
    print("Hello, world!")
    # Example usage of factorial
    n = 5
    print(f"Factorial of {n} is {factorial(n)}")

def factorial(n):
    """
    Calculate the factorial of a non-negative integer n.

    The factorial of a number n (n!) is the product of all positive integers less than or equal to n.
    For example, 5! = 5 * 4 * 3 * 2 * 1 = 120.

    Parameters:
        n (int): A non-negative integer whose factorial is to be computed.

    Returns:
        int: The factorial of the input integer n.

    Raises:
        ValueError: If n is negative, since factorial is not defined for negative numbers.
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

if __name__ == "__main__":
    main()
