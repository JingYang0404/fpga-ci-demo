import itertools

import cocotb
from cocotb.triggers import Timer


def model(a, b, c):
    """What the circuit SHOULD do, written in plain Python."""
    return (a & b) | c


@cocotb.test()
async def test_truth_table(dut):
    """Try all 8 input combinations."""
    for a, b, c in itertools.product([0, 1], repeat=3):
        dut.a.value = a
        dut.b.value = b
        dut.c.value = c

        await Timer(1, "ns")

        got = int(dut.y.value)
        expected = model(a, b, c)
        dut._log.info(f"a={a} b={b} c={c} -> y={got} (expected {expected})")
        assert got == expected, f"a={a} b={b} c={c}: got {got}, expected {expected}"
