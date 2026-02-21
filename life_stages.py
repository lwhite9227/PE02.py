# Set a value for age
age = int(input("Enter a person's age: "))

# Determine life stage using if-elif-else chain
if age < 2:
    print(f"The person who is {age} years old is a baby.")
elif age < 4:
    print(f"The person who is {age} years old is a toddler.")
elif age < 13:
    print(f"The person who is {age} years old is a kid.")
elif age < 20:
    print(f"The person who is {age} years old is a teenager.")
elif age < 65:
    print(f"The person who is {age} years old is an adult.")
else:
    print(f"The person who is {age} years old is an elder.")
