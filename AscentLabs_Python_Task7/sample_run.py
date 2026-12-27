"""Print a reproducible, fictional terminal demo for the README screenshot.

Run: python sample_run.py
The generated example is illustrative output; it is not a real account password.
"""
from backend.password_utils import check_password_strength, generate_password


def main():
    print("=" * 62)
    print("                 CRYPTGUARD")
    print("       PASSWORD STRENGTH CHECKER & GENERATOR")
    print("=" * 62)
    print("\nChoose an option (1-3): 1")
    print("Enter a fictional password to analyse: DemoPass123!")
    result = check_password_strength("DemoPass123!")
    print(f"\nStrength score : {result['score']}/100")
    print(f"Rating         : {result['rating']}")
    print("Checks:")
    for key, passed in result["checks"].items():
        print(f"  {'[✓]' if passed else '[ ]'} {key.replace('_', ' ').title()}")
    print(f"Suggestion     : {result['advice']}")
    print("\nChoose an option (1-3): 2")
    print("Password length (8-64): 16")
    print("Include uppercase letters? [Y/n]: y")
    print("Include lowercase letters? [Y/n]: y")
    print("Include numbers? [Y/n]: y")
    print("Include symbols? [Y/n]: y")
    print("Exclude confusing characters? [y/N]: y")
    # Generate a fresh secure value each time this demo is run.
    generated = generate_password(16, True, True, True, True, True)
    print(f"\nGenerated password: {generated}")
    print("Tip: Save it in a trusted password manager.")
    print("\nChoose an option (1-3): 3")
    print("\nThank you for using CRYPTGUARD. Stay secure!")
    print("=" * 62)


if __name__ == "__main__":
    main()
