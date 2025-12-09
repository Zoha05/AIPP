def is_leap_year(year):

    # First check if year is divisible by 4
    if year % 4 == 0:
        # If year is divisible by 100, it must also be divisible by 400
        if year % 100 == 0:
            return year % 400 == 0
        return True
    return False


# Get input from user
year = int(input("Enter a year to check if it's a leap year: "))

# Check and display result
result = is_leap_year(year)
if result:
    print(f"{year} is a leap year!")
else:
    print(f"{year} is not a leap year.")
