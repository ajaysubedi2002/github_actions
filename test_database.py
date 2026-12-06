import os
import sys


def main():
    required_variables = ("DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD")
    missing_variables = [
        name for name in required_variables if not os.environ.get(name, "").strip()
    ]

    if missing_variables:
        print(
            "Missing required database configuration: "
            + ", ".join(missing_variables),
            file=sys.stderr,
        )
        return 1

    try:
        port = int(os.environ["DB_PORT"])
    except ValueError:
        print("DB_PORT must be an integer.", file=sys.stderr)
        return 1

    if not 1 <= port <= 65535:
        print("DB_PORT must be between 1 and 65535.", file=sys.stderr)
        return 1

    print(f"Database configuration is valid for {os.environ['DB_HOST']}:{port}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
