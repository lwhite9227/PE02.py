def generate_fibonacci(n):
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i - 1] + fib_sequence[i - 2])
    return fib_sequence


def main():
    try:
        count = int(input("How many Fibonacci numbers do you want to generate? ").strip())
        if count < 0:
            print("Please enter a non-negative number.")
            return
    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    fibonacci_numbers = generate_fibonacci(count)
    
    if count == 0:
        print("No Fibonacci numbers generated.")
    else:
        print(f"The first {count} Fibonacci number(s):")
        print(fibonacci_numbers)


if __name__ == "__main__":
    main()
