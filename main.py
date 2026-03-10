def print_triangle(rows):
    if rows <= 0:
        print("Number of rows must be positive.")
        return
    
    for i in range(1, rows + 1):
        # Print spaces first, then stars
        print(" " * (rows - i) + "*" * i)

rows = int(input("Enter the number of rows: "))
print_triangle(rows)