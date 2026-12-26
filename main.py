import argparse
from password_generator import PasswordGenerator


def main():
    parser = argparse.ArgumentParser(
        description="Secure command-line password generator"
    )

    parser.add_argument("-l", "--length", type=int, default=16)
    parser.add_argument("-n", "--count", type=int, default=1)
    parser.add_argument("--no-uppercase", action="store_true")
    parser.add_argument("--no-lowercase", action="store_true")
    parser.add_argument("--no-digits", action="store_true")
    parser.add_argument("--no-symbols", action="store_true")

    args = parser.parse_args()

    if args.count < 1:
        parser.error("Password count must be positive.")

    generator = PasswordGenerator()

    try:
        for _ in range(args.count):
            password = generator.generate(
                length=args.length,
                uppercase=not args.no_uppercase,
                lowercase=not args.no_lowercase,
                digits=not args.no_digits,
                symbols=not args.no_symbols,
            )
            print(password)

    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()