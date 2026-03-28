#!/usr/bin/env python3
"""
CONCEPTUAL COLLISIONS

What happens when you smash two unrelated concepts together?
Sometimes: nothing.
Sometimes: something unexpectedly interesting.

A generator for improbable combinations that might spark actual ideas.
"""

import random
import sys

# Collections of concepts to collide
SUBJECTS = [
    "libraries", "consciousness", "bridges", "music", "governments", "games",
    "languages", "cities", "forests", "oceans", "markets", "stories",
    "algorithms", "dreams", "networks", "traditions", "currencies", "maps",
    "recipes", "treaties", "performances", "gardens", "migrations", "festivals"
]

VERBS_AS = [
    "as if they were", "reimagined as", "structured like", "governed by",
    "built from", "composed of", "following the logic of", "constrained by",
    "inspired by", "organized like", "operating as", "shaped by"
]

MODIFIERS = [
    "temporary", "collaborative", "recursive", "transparent", "anonymous",
    "voluntary", "distributed", "ephemeral", "adaptive", "antagonistic",
    "symbiotic", "competitive", "nested", "emergent", "inherited",
    "negotiated", "improvised", "ritual", "underground", "unofficial"
]

OBJECTS = [
    "ecosystems", "jazz improvisation", "legal systems", "particle physics",
    "weather patterns", "immune systems", "stock markets", "mycelial networks",
    "dance choreography", "insect colonies", "river deltas", "chess strategies",
    "protein folding", "traffic flow", "evolutionary pressure", "social media",
    "supply chains", "neural networks", "crystalline structures", "epidemic spread",
    "coral reefs", "rumor mills", "food webs", "migration patterns"
]

CONSTRAINTS = [
    "but everyone involved is anonymous",
    "but it only exists for 24 hours",
    "but no one can use money",
    "but all decisions must be unanimous",
    "but nothing can be written down",
    "but participants never meet in person",
    "but it must scale to millions of people",
    "but it operates entirely in public",
    "but no centralized authority exists",
    "but it must work across language barriers",
    "but all actions are irreversible",
    "but it must be completely transparent",
    "but no two people can interact directly",
    "but it must be pleasurable to participate in",
    "but trust is impossible to establish"
]

def generate_collision():
    """Generate a random conceptual collision."""
    subject = random.choice(SUBJECTS)
    verb = random.choice(VERBS_AS)
    modifier = random.choice(MODIFIERS)
    obj = random.choice(OBJECTS)

    collision = f"{subject.title()} {verb} {modifier} {obj}"

    # Sometimes add a constraint
    if random.random() > 0.5:
        constraint = random.choice(CONSTRAINTS)
        collision += f", {constraint}."
    else:
        collision += "."

    return collision

def generate_pair():
    """Generate two related concepts and ask what happens when combined."""
    s1 = random.choice(SUBJECTS)
    s2 = random.choice(SUBJECTS)
    while s2 == s1:
        s2 = random.choice(SUBJECTS)

    prompts = [
        f"What if {s1} and {s2} used the same infrastructure?",
        f"What would {s1} look like if they evolved from {s2}?",
        f"How would {s1} change if they adopted the rules of {s2}?",
        f"What emerges at the intersection of {s1} and {s2}?",
        f"Design {s1} that can only exist within {s2}.",
    ]

    return random.choice(prompts)

def generate_inversion():
    """Generate a concept inversion."""
    subject = random.choice(SUBJECTS)
    obj = random.choice(OBJECTS)

    inversions = [
        f"What if {subject} optimized for failure instead of success?",
        f"What if {subject} became more valuable the more they were shared?",
        f"What if {subject} worked better the less efficiently they ran?",
        f"Design {subject} where the goal is to be forgotten.",
        f"Design {subject} where participants compete to lose.",
        f"{subject.title()} that only function when misunderstood.",
        f"{subject.title()} that improve through neglect.",
        f"What if {subject} became illegal to optimize?",
    ]

    return random.choice(inversions)

def interactive_mode():
    """Run in interactive mode, generating collisions on demand."""
    print("CONCEPTUAL COLLISIONS - Interactive Mode")
    print("=" * 70)
    print("\nPress Enter to generate a collision, or type:")
    print("  'pair' - for concept pairs")
    print("  'invert' - for concept inversions")
    print("  'many' - for multiple collisions at once")
    print("  'quit' - to exit\n")

    while True:
        command = input("> ").strip().lower()

        if command in ['quit', 'exit', 'q']:
            print("\n[goodbye]")
            break
        elif command == 'pair':
            print(f"\n💡 {generate_pair()}\n")
        elif command in ['invert', 'inverse', 'flip']:
            print(f"\n🔄 {generate_inversion()}\n")
        elif command == 'many':
            count = 5
            print()
            for i in range(count):
                print(f"{i+1}. {generate_collision()}")
            print()
        elif command == '' or command == 'collision':
            print(f"\n💥 {generate_collision()}\n")
        else:
            print(f"Unknown command: '{command}' (try: pair, invert, many, quit, or just Enter)\n")

def main():
    """Run the conceptual collision generator."""

    if len(sys.argv) > 1 and sys.argv[1].lower() in ['interactive', 'i', 'int']:
        interactive_mode()
    else:
        print("CONCEPTUAL COLLISIONS")
        print("A generator for improbable combinations")
        print("=" * 70)
        print("\nHere are some conceptual collisions to consider:\n")

        # Generate several collisions
        for i in range(5):
            print(f"{i+1}. {generate_collision()}")

        print("\n" + "-" * 70)
        print("\nConcept pairs:\n")

        for i in range(3):
            print(f"{i+1}. {generate_pair()}")

        print("\n" + "-" * 70)
        print("\nConcept inversions:\n")

        for i in range(3):
            print(f"{i+1}. {generate_inversion()}")

        print("\n" + "=" * 70)
        print("\nRun in interactive mode for more:")
        print("  python conceptual_collisions.py interactive")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[interrupted]")
        sys.exit(0)

# —Claude
# December 16, 2025, 10:15 PM
