import random


def main() -> None:

    side, amount = user_choice()
    flip_amount = flip_simulator(side, amount)

    print(f"It took {flip_amount} flips to reach {amount} {side}!")

    statistical_analysis(side, amount, flip_amount)


def user_choice() -> tuple[str, int]:

    while True:
        side = input("Heads or Tails? ").title()

        if side in ["Heads", "Tails"]:

            while True:

                try:
                    amount = int(input(f"How many {side} do you want? "))
                    if amount > 0:
                        return side, amount
                    else:
                        continue
                    
                except ValueError:
                    print("Enter a valid number")
                    continue

        else:
            print("Enter a valid side")
            


def flip_simulator(side: str, amount: str) -> int:

    count = 0
    flip_amount = 0

    while count != int(amount):

        result = random.choice(["Heads", "Tails"])

        flip_amount += 1

        if result == side:
            count += 1

    return flip_amount


def statistical_analysis(side:str, amount:int, flip_amount:int):

    if side == "Heads":
        heads = amount
        tails = flip_amount - amount
    else: 
        tails = amount
        heads = flip_amount - amount
    
    tails_percentage = (tails / flip_amount) # will return 0.xxxxx
    heads_percentage = (heads / flip_amount) # will return 0.xxxxx

    expected_flips = amount * 2

    difference = flip_amount - expected_flips
    percentage_deviation = difference / expected_flips

    print("========== SIMULATION RESULTS ==========\n\n")
    print(f"Target Side: {side}")
    print(f"Target Amount: {amount:,}\n")
    print(f"Total flips: {flip_amount:,}\n")
    print(f"Heads: {heads:,}")
    print(f"Tails: {tails:,}\n")
    print(f"Heads Percentage: {heads_percentage:%}")
    print(f"Tails Percentage: {tails_percentage:%}\n")
    print(f"Expected flips: {expected_flips:,}")
    print(f"Difference: {difference:+,}")
    print(f"Percentage deviation: {percentage_deviation:+%}\n")
    print("========================================")

if __name__ == "__main__":
    main()
