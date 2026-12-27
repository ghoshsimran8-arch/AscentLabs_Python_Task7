"""Interactive terminal version of CRYPTGUARD."""
from backend.password_utils import check_password_strength, generate_password


def ask_yes_no(prompt, default=True):
    suffix = " [Y/n]: " if default else " [y/N]: "
    answer = input(prompt + suffix).strip().lower()
    return default if not answer else answer in {"y", "yes"}


def run():
    print("\n" + "=" * 58)
    print("                 CRYPTGUARD")
    print("       PASSWORD STRENGTH CHECKER & GENERATOR")
    print("=" * 58)
    while True:
        print("\n1. Check password strength")
        print("2. Generate secure password")
        print("3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            password = input("Enter a fictional password to analyse: ")
            result = check_password_strength(password)
            print(f"\nStrength score : {result['score']}/100")
            print(f"Rating         : {result['rating']}")
            print("Checks:")
            for key, passed in result["checks"].items():
                print(f"  {'[✓]' if passed else '[ ]'} {key.replace('_', ' ').title()}")
            print(f"Suggestion     : {result['advice']}")
        elif choice == "2":
            try:
                length = int(input("Password length (8-64): "))
                upper = ask_yes_no("Include uppercase letters?")
                lower = ask_yes_no("Include lowercase letters?")
                numbers = ask_yes_no("Include numbers?")
                symbols = ask_yes_no("Include symbols?")
                exclude = ask_yes_no("Exclude confusing characters?", default=False)
                password = generate_password(length, upper, lower, numbers, symbols, exclude)
                print(f"\nGenerated password: {password}")
                print("Tip: Save it in a trusted password manager.")
            except ValueError as exc:
                print(f"\nError: {exc}")
        elif choice == "3":
            print("\nThank you for using CRYPTGUARD. Stay secure!")
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    run()
