while True:
    weight = input("Enter your weight (or 'Q' for quit): ")
    if weight.upper() == "Q":
        break

    try:
        weight = float(weight)
    except ValueError:
        print("Invalid number!")
        continue

    unit = input("Type 'L' for pounds, 'K' for kilograms: ").upper()

    if unit == "L":
        converted = round(weight/2.205, 2)
        print(f"your weight is {converted} kgs.")
           
    elif unit == "K":
        converted = round(weight*2.205, 2)
        print(f"your weight is {converted} lbs.")
        
    else:
       print(f"{unit} is not a valid unit!")
