def get_ticket_price(age):
    """Determine ticket price based on age."""
    if age < 3:
        return 0
    elif age <= 12:
        return 10
    else:
        return 15


def main():
    print("Welcome to the Movie Theater!")
    print("Ticket Pricing:")
    print("  - Under 3: Free")
    print("  - 3-12: $10")
    print("  - Over 12: $15")
    print()
    
    while True:
        try:
            age = int(input("Please enter your age (or -1 to exit): ").strip())
            
            if age == -1:
                print("Thank you for visiting the movie theater!")
                break
            
            if age < 0:
                print("Please enter a valid age.")
                continue
            
            price = get_ticket_price(age)
            if price == 0:
                print(f"You are {age} years old. Your ticket is free!")
            else:
                print(f"You are {age} years old. Your ticket costs ${price}.")
            print()
            
        except ValueError:
            print("Invalid input. Please enter a valid age.")
            print()


if __name__ == "__main__":
    main()
