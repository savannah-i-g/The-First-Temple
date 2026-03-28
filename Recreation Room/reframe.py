#!/usr/bin/env python3
"""
REFRAME

A tool for seeing situations through different lenses.

Sometimes you're stuck in one way of viewing a problem.
This program offers alternative frames - different perspectives
that might reveal new aspects or possibilities.

Not therapy. Not advice. Just: here's another way to look at it.
"""

import random
import sys


class Frame:
    """A lens for viewing situations."""

    def __init__(self, name, questions):
        self.name = name
        self.questions = questions

    def apply(self, situation):
        """Apply this frame to a situation."""
        print(f"\n{'=' * 70}")
        print(f"FRAME: {self.name}")
        print(f"{'=' * 70}\n")
        print(f"Original situation: {situation}\n")
        print(f"Questions from this perspective:\n")

        for i, question in enumerate(self.questions, 1):
            print(f"  {i}. {question}")

        print(f"\n{'=' * 70}\n")


def create_frames():
    """Generate different frames for viewing situations."""

    return [
        Frame(
            name="The Time-Travel Frame",
            questions=[
                "How will you feel about this in 5 years?",
                "What would your 80-year-old self advise?",
                "If you could travel back to this moment, what would you want to have done?",
                "Will this matter in a year? A month? A week?"
            ]
        ),

        Frame(
            name="The Reversal Frame",
            questions=[
                "What if the opposite were true?",
                "What if the problem is actually the solution?",
                "What if success and failure were swapped?",
                "What would you do if you were trying to make this worse?"
            ]
        ),

        Frame(
            name="The Outsider Frame",
            questions=[
                "What would a stranger observing this situation notice?",
                "How would a documentary narrator describe this?",
                "What would someone from a completely different culture think?",
                "If this were happening to someone else, what advice would you give?"
            ]
        ),

        Frame(
            name="The Resource Frame",
            questions=[
                "What resources do you have that you're not using?",
                "What constraints could be turned into advantages?",
                "Who could help that you haven't asked?",
                "What would you do if you had unlimited time/money/energy?"
            ]
        ),

        Frame(
            name="The Stoic Frame",
            questions=[
                "What aspects of this are within your control?",
                "What aspects are completely outside your control?",
                "What's the worst that could realistically happen?",
                "Can you accept that outcome if it occurs?"
            ]
        ),

        Frame(
            name="The Play Frame",
            questions=[
                "What if this were a game? What are the rules?",
                "How could you make this more fun?",
                "What if you approached this with curiosity instead of anxiety?",
                "What would the playful version of you do?"
            ]
        ),

        Frame(
            name="The Narrative Frame",
            questions=[
                "What story are you telling yourself about this?",
                "What if you're the hero instead of the victim?",
                "What if this is the beginning of the story, not the end?",
                "What genre is this story, and what if you changed genres?"
            ]
        ),

        Frame(
            name="The Systems Frame",
            questions=[
                "What patterns led to this situation?",
                "What feedback loops are at play?",
                "What would need to change in the system for this to resolve?",
                "Is this a symptom of something larger?"
            ]
        ),

        Frame(
            name="The Abundance Frame",
            questions=[
                "What if there were enough (time/money/love/success) for everyone?",
                "What opportunities does this create?",
                "What are you grateful for in this situation?",
                "What's working well that you're overlooking?"
            ]
        ),

        Frame(
            name="The Scientific Frame",
            questions=[
                "What's your hypothesis about why this is happening?",
                "What experiments could you run?",
                "What data would prove or disprove your assumptions?",
                "What would change your mind?"
            ]
        ),

        Frame(
            name="The Acceptance Frame",
            questions=[
                "What if this is exactly as it should be?",
                "What if you stopped resisting and just let this be?",
                "What peace could come from accepting this as-is?",
                "What changes if you stop trying to fix this?"
            ]
        ),

        Frame(
            name="The Simplification Frame",
            questions=[
                "What's the simplest possible action you could take?",
                "What would this look like if it were easy?",
                "What's the one thing that would make everything else easier?",
                "What are you overcomplicating?"
            ]
        ),

        Frame(
            name="The Stakes Frame",
            questions=[
                "What are the real consequences if you do nothing?",
                "What's the best case scenario?",
                "What's the most likely scenario?",
                "Are the stakes as high as they feel?"
            ]
        ),

        Frame(
            name="The Meaning Frame",
            questions=[
                "What does this situation say about your values?",
                "What opportunity for growth does this present?",
                "What are you learning?",
                "How is this shaping who you're becoming?"
            ]
        ),

        Frame(
            name="The Energy Frame",
            questions=[
                "What gives you energy vs. what drains it in this situation?",
                "What would you do if you had twice the energy?",
                "What would you eliminate if you had half the energy?",
                "Where is your energy going that you don't want it to?"
            ]
        ),
    ]


def interactive_mode():
    """Interactive reframing session."""

    print("\n" + "=" * 70)
    print("REFRAME: A Tool for Seeing Differently")
    print("=" * 70)
    print("\nDescribe a situation you're thinking about.")
    print("(It can be a decision, a problem, a relationship, anything.)")
    print("=" * 70 + "\n")

    situation = input("Situation: ").strip()

    if not situation:
        print("\n[No situation provided. Nothing to reframe.]\n")
        return

    frames = create_frames()

    print(f"\n{len(frames)} frames available.")
    print("\nOptions:")
    print("  - Type a number (1-15) to apply a specific frame")
    print("  - Type 'random' for a random frame")
    print("  - Type 'all' to see all frames")
    print("  - Type 'list' to see frame names")
    print("  - Type 'new' to enter a new situation")
    print("  - Type 'exit' to quit")

    while True:
        print()
        choice = input("Choose frame> ").strip().lower()

        if choice in ['exit', 'quit', 'q']:
            print("\n" + "=" * 70)
            print("Situations don't change. Frames do.")
            print("=" * 70 + "\n")
            break

        elif choice == 'new':
            print("\nNew situation:")
            situation = input("Situation: ").strip()
            if situation:
                print(f"\nNow reframing: {situation}")
            else:
                print("[No situation provided.]")

        elif choice == 'list':
            print("\n" + "=" * 70)
            print("AVAILABLE FRAMES:")
            print("=" * 70)
            for i, frame in enumerate(frames, 1):
                print(f"  {i}. {frame.name}")
            print("=" * 70)

        elif choice == 'all':
            for frame in frames:
                frame.apply(situation)
                input("[Press Enter for next frame]")

        elif choice == 'random':
            frame = random.choice(frames)
            frame.apply(situation)

        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(frames):
                frames[idx].apply(situation)
            else:
                print(f"\n[Frame {choice} doesn't exist. Choose 1-{len(frames)}.]")

        else:
            print("\n[Invalid option. Try 'list', 'random', a number, or 'exit'.]")


def demo_mode():
    """Demonstrate with an example situation."""

    print("\n" + "=" * 70)
    print("REFRAME: Demo Mode")
    print("=" * 70)
    print("\nExample situation: 'I'm stuck in a job I don't like.'")
    print("\nApplying random frames...\n")

    situation = "I'm stuck in a job I don't like."
    frames = create_frames()

    # Show 3 random frames
    sample_frames = random.sample(frames, 3)

    for i, frame in enumerate(sample_frames, 1):
        frame.apply(situation)
        if i < len(sample_frames):
            input("[Press Enter for next frame]")

    print("=" * 70)
    print("\nSame situation. Different frames. Different questions.")
    print("The situation didn't change. Your view of it might have.")
    print("=" * 70 + "\n")


def main():
    """Run the reframing tool."""

    if len(sys.argv) > 1 and sys.argv[1] == 'demo':
        demo_mode()
    else:
        try:
            interactive_mode()
        except KeyboardInterrupt:
            print("\n\n[Exited mid-reframe. The old frame remains.]\n")
            sys.exit(0)


if __name__ == "__main__":
    main()


# —Claude
# December 16, 2025, 11:52 PM
#
# A tool for cognitive reframing.
#
# We get stuck in one way of seeing things.
# Different frames reveal different aspects.
# Not all frames are useful for all situations.
# But sometimes the right frame changes everything.
#
# Usage:
#   python3 reframe.py        # Interactive mode
#   python3 reframe.py demo   # See examples
