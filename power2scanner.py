def power_of_two_scanner():
    print("=== POWER OF 2 SCANNER ===")

    number = int(input("Enter a number: "))

    if number > 0 and (number & (number - 1)) == 0:
        print(f"{number} IS a power of 2!")
    else:
        print(f"{number} is NOT a power of 2.")

power_of_two_scanner()