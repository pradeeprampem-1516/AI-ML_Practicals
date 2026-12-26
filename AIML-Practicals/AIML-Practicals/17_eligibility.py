"""Practical 17: Rule-based legal eligibility checker (India, simplified)."""


def check(age, citizen, has_licence_test):
    return {
        "Voting": age >= 18 and citizen,
        "Driving (car)": age >= 18 and has_licence_test,
        "Employment": age >= 18,
    }


if __name__ == "__main__":
    age = int(input("Age: "))
    citizen = input("Indian citizen? (y/n): ").lower() == "y"
    test = input("Passed driving test? (y/n): ").lower() == "y"
    for name, ok in check(age, citizen, test).items():
        print(f"{name}: {'Eligible' if ok else 'Not eligible'}")
