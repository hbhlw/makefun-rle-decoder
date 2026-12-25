import re
import sys


def main() -> None:
    data = sys.stdin.buffer.readline().strip()
    decoded = b"".join(
        match.group(2) * int(match.group(1))
        for match in re.finditer(rb"(\d+)(.)", data, re.DOTALL)
    )
    sys.stdout.buffer.write(decoded + b"\n")


if __name__ == "__main__":
    main()
