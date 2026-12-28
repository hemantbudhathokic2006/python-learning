# Question 017: Print the day name for a number using match-case.

day = int(input("Day (1-3): "))
match day:
    case 1:
        print("Sunday")
    case 2:
        print("Monday")
    case 3:
        print("Tuesday")
    case _:
        print("Unknown")
