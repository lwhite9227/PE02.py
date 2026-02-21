# Pattern 1: Stars with spacing (based on example)
print("Pattern 1: Stars with increasing spaces and stars")
for i in range(2, 5):
    # Print leading spaces
    for j in range(i):
        print(' ', end='')
    
    # Print stars
    for j in range(i):
        print('*', end='')
    
    # Print trailing spaces
    for j in range(i):
        print(' ', end='')
    
    print()  # New line

print()

# Pattern 2: Right triangle
print("Pattern 2: Right triangle")
for i in range(1, 6):
    for j in range(i):
        print('*', end='')
    print()

print()

# Pattern 3: Diamond pattern
print("Pattern 3: Diamond pattern")
n = 5
# Upper half
for i in range(1, n + 1):
    for j in range(n - i):
        print(' ', end='')
    for j in range(2 * i - 1):
        print('*', end='')
    print()

# Lower half
for i in range(n - 1, 0, -1):
    for j in range(n - i):
        print(' ', end='')
    for j in range(2 * i - 1):
        print('*', end='')
    print()

print()

# Pattern 4: Hollow rectangle
print("Pattern 4: Hollow rectangle")
rows, cols = 5, 8
for i in range(rows):
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == 0 or j == cols - 1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
