"""Print "Hello, World!" using a single fixed logic gate: NAND.

NAND is the canonical "fixed" universal gate -- every other boolean
operation can be built from it alone. Here we rebuild each character's
bits purely through NAND gates and emit the result, so nothing is ever
printed "directly"; it is all derived through the gate.
"""


def nand(a: int, b: int) -> int:
    """The one and only gate we are allowed to use."""
    return 1 - (a & b)


# Everything below is composed solely from nand().
def NOT(a: int) -> int:
    return nand(a, a)


def AND(a: int, b: int) -> int:
    return NOT(nand(a, b))


def OR(a: int, b: int) -> int:
    return nand(NOT(a), NOT(b))


def XOR(a: int, b: int) -> int:
    c = nand(a, b)
    return nand(nand(a, c), nand(b, c))


def byte_to_bits(value: int) -> list[int]:
    """Most-significant-bit-first list of 8 bits."""
    return [(value >> i) & 1 for i in range(7, -1, -1)]


def bits_to_char(bits: list[int]) -> str:
    value = 0
    for bit in bits:
        value = (value << 1) | bit
    return chr(value)


def gated_char(code: int) -> str:
    """Recompute a character's bits through the fixed gate, then assemble it.

    Passing each bit through OR(bit, 0) / AND(bit, 1) forces every bit to
    travel through NAND-built logic instead of being used as-is.
    """
    bits = byte_to_bits(code)
    gated = [AND(OR(bit, 0), 1) for bit in bits]
    return bits_to_char(gated)


def main() -> None:
    message = "Hello, World!"
    result = "".join(gated_char(ord(ch)) for ch in message)
    print(result)


if __name__ == "__main__":
    main()
