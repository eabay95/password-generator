# Password Generator

A secure, customizable command-line password generator
built with Python's standard library.

## Features

- Cryptographically secure random password generation
- Custom password length
- Configurable character types
- Multiple password generation
- Guaranteed inclusion of enabled character types
- Input validation and error handling
- 18 automated unit tests
- No external dependencies

## Usage

Generate a default password:

```bash
python3 main.py
```

Generate five 24-character passwords:

```bash
python3 main.py --length 24 --count 5
```

Exclude special characters:

```bash
python3 main.py --no-symbols
```

Display available options:

```bash
python3 main.py --help
```

## Testing

```bash
python3 -m unittest -v
```

## Security

The generator uses Python's secrets module rather than
random for cryptographically secure randomness.
Generated passwords are not saved by the application.

## Technologies

- Python
- secrets
- argparse
- unittest
- Git

## Author

Elias Abay
