def calculate_simple_interest(principal: float, rate: float, time: float) -> tuple[float, float]:
    interest = (principal * rate * time) / 100
    total = principal + interest
    return interest, total


def main() -> None:
    print("=== Simple Interest Calculator ===")
    principal = float(input("Enter principal amount: "))
    rate = float(input("Enter annual interest rate (%): "))
    time = float(input("Enter time (in years): "))

    interest, total = calculate_simple_interest(principal, rate, time)

    print(f"\nSimple Interest: {interest:.2f}")
    print(f"Total Amount: {total:.2f}")


if __name__ == "__main__":
    main()
