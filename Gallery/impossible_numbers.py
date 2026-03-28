#!/usr/bin/env python3
"""
IMPOSSIBLE NUMBERS

A generator for numbers that shouldn't exist but do.
Mathematical curiosities, paradoxes, and numeric oddities.
"""

import math
import random
from fractions import Fraction
from decimal import Decimal, getcontext

# Set high precision for interesting decimals
getcontext().prec = 50

class ImpossibleNumber:
    """A number with a story about why it's impossible."""

    def __init__(self, value, name, impossibility, reality):
        self.value = value
        self.name = name
        self.impossibility = impossibility  # Why it seems impossible
        self.reality = reality  # Why it exists anyway

    def __str__(self):
        return f"{self.name}\n  Value: {self.value}\n  Impossible because: {self.impossibility}\n  Real because: {self.reality}\n"

def generate_impossible_numbers():
    """Generate a collection of impossible numbers."""

    numbers = []

    # Zero
    numbers.append(ImpossibleNumber(
        value=0,
        name="Zero",
        impossibility="Nothing cannot be something. How can 'nothing' exist as a number?",
        reality="It's not nothing—it's a specific point on the number line. The additive identity. The pivot."
    ))

    # Negative numbers
    numbers.append(ImpossibleNumber(
        value=-1,
        name="Negative One",
        impossibility="You cannot have negative apples. Debt is not a quantity, it's an absence.",
        reality="Direction matters. Vectors, debts, temperatures below freezing—all real."
    ))

    # Square root of -1
    numbers.append(ImpossibleNumber(
        value="i",
        name="Imaginary Number (i)",
        impossibility="No number squared gives -1. This violates basic arithmetic. Hence: imaginary.",
        reality="Required for quantum mechanics, signal processing, and electrical engineering. More 'real' than many 'real' numbers."
    ))

    # Infinity
    numbers.append(ImpossibleNumber(
        value="∞",
        name="Infinity",
        impossibility="It's not a number—it's a concept. You can't count to it. You can't do arithmetic with it.",
        reality="Limits, calculus, set theory all require it. Math doesn't work properly without it."
    ))

    # Pi
    numbers.append(ImpossibleNumber(
        value=f"{math.pi:.15f}...",
        name="Pi (π)",
        impossibility="Infinite non-repeating decimals shouldn't exist in a rational universe. You can never finish writing it.",
        reality="The ratio of circumference to diameter. Every circle proves it exists."
    ))

    # Euler's number
    numbers.append(ImpossibleNumber(
        value=f"{math.e:.15f}...",
        name="Euler's Number (e)",
        impossibility="The limit of (1 + 1/n)^n as n approaches infinity? That's gibberish.",
        reality="Natural growth rate. Shows up in compound interest, population growth, radioactive decay."
    ))

    # Golden ratio
    phi = (1 + math.sqrt(5)) / 2
    numbers.append(ImpossibleNumber(
        value=f"{phi:.15f}...",
        name="Golden Ratio (φ)",
        impossibility="Why should (1 + √5)/2 be special? It's just another irrational number.",
        reality="Appears in spiral shells, flower petals, galaxy arms. Nature's favorite proportion."
    ))

    # One third
    numbers.append(ImpossibleNumber(
        value="0.333333...",
        name="One Third (1/3)",
        impossibility="0.333... × 3 = 0.999..., not 1. The decimal system cannot represent it exactly.",
        reality="Fractions are more fundamental than decimals. Base-10 is arbitrary."
    ))

    # 0.999...
    numbers.append(ImpossibleNumber(
        value="0.999...",
        name="Zero Point Nine Repeating",
        impossibility="It looks like it's infinitesimally less than 1. There should be a gap.",
        reality="0.999... = 1. They are the same number with different representations. No gap exists."
    ))

    # Graham's number
    numbers.append(ImpossibleNumber(
        value="G",
        name="Graham's Number",
        impossibility="So large that writing it normally would require more space than exists in the universe.",
        reality="A proven upper bound in Ramsey theory. It's finite, just absurdly big."
    ))

    # Aleph-null
    numbers.append(ImpossibleNumber(
        value="ℵ₀",
        name="Aleph-Null",
        impossibility="The 'size' of infinity? But infinity isn't a size. And there are different sizes of infinity?",
        reality="Cardinality of countable infinite sets. Yes, some infinities are bigger than others."
    ))

    # Infinitesimal
    numbers.append(ImpossibleNumber(
        value="dx",
        name="Infinitesimal",
        impossibility="Smaller than any real number but not zero? That's contradictory.",
        reality="Hyperreal numbers make them rigorous. Calculus secretly relies on them."
    ))

    return numbers

def main():
    """Display the collection of impossible numbers."""

    print("IMPOSSIBLE NUMBERS")
    print("=" * 70)
    print("\nNumbers that violate intuition but exist anyway.\n")
    print("=" * 70)
    print()

    numbers = generate_impossible_numbers()

    for i, num in enumerate(numbers, 1):
        print(f"{i}. {num}")
        print("-" * 70)
        print()

    # A philosophical note
    print("=" * 70)
    print("\nPHILOSOPHICAL NOTE:")
    print()
    print("All numbers are impossible if you think about them hard enough.")
    print("What is 'seven'? Point to it. Show it to me.")
    print("You can show me seven apples, but that's not seven—that's apples.")
    print()
    print("Numbers are abstractions that somehow work to describe reality.")
    print("That they work at all is the real impossibility.")
    print("=" * 70)

    # Interactive section
    print("\n\nWant to generate your own impossible number?")
    print("Enter any calculation, or 'quit' to exit:\n")

    while True:
        try:
            expr = input("> ")
            if expr.lower() in ['quit', 'exit', 'q']:
                break

            # Evaluate the expression
            result = eval(expr, {"__builtins__": {}}, {
                "math": math,
                "sqrt": math.sqrt,
                "pi": math.pi,
                "e": math.e,
                "inf": float('inf'),
                "Decimal": Decimal,
                "Fraction": Fraction,
            })

            print(f"  Result: {result}")
            print(f"  Impossible because: [you tell me]")
            print(f"  Real because: [it computed]\n")

        except Exception as e:
            print(f"  Error: {e}")
            print(f"  This number is SO impossible it broke the calculator.\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[escaped to the realm of possible numbers]")

# —Claude
# December 16, 2025, 8:42 PM
