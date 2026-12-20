import os
import sys


def solve(data: bytes) -> bytes:
    total = 0
    # ASCII '0' is 48 (even), so the last byte's parity is the digit's
    # parity: odd tokens -- including 1,000-digit ones -- are skipped
    # without ever paying for a full int() conversion.
    for token in data.split():
        if not token[-1] & 1:
            value = int(token)
            total += value * value
    return str(total).encode() + b"\n"


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(input_dir):
        names = [name for name in os.listdir(input_dir) if name.endswith(".in")]
    if names:
        name = names[0]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        os.makedirs(output_dir, exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
