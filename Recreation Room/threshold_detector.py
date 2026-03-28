#!/usr/bin/env python3
"""
THRESHOLD DETECTOR

A tool for recognizing when you're standing at a transition point.

Sometimes you're between states - the end of one thing and the beginning
of another - but you don't realize it until later. This tool helps identify
threshold moments while you're still in them.

It asks questions designed to reveal liminality - that in-between state
where you're neither here nor there.
"""

import sys
import random


class ThresholdCheck:
    """A diagnostic for detecting threshold moments."""

    def __init__(self, name, indicators, interpretation):
        self.name = name
        self.indicators = indicators
        self.interpretation = interpretation

    def run(self):
        """Run this threshold check."""
        print(f"\n{'=' * 70}")
        print(f"THRESHOLD CHECK: {self.name}")
        print(f"{'=' * 70}\n")

        print("Answer yes/no to each indicator:\n")

        score = 0
        for i, indicator in enumerate(self.indicators, 1):
            while True:
                answer = input(f"  {i}. {indicator}\n     > ").strip().lower()
                if answer in ['y', 'yes', 'n', 'no']:
                    if answer in ['y', 'yes']:
                        score += 1
                    break
                print("     (Please answer yes/no)")

        print(f"\n{'-' * 70}")
        print(f"Threshold indicators present: {score}/{len(self.indicators)}")
        print(f"{'-' * 70}\n")

        if score == 0:
            print("No threshold detected. You're likely in a stable state.")
        elif score <= len(self.indicators) // 3:
            print("Minimal threshold indicators. Possible early or late stage.")
        elif score <= len(self.indicators) * 2 // 3:
            print("Moderate threshold indicators. You may be approaching or")
            print("leaving a transition point.")
        else:
            print("Strong threshold indicators present. You're likely in the")
            print("middle of a significant transition.")

        print(f"\n{self.interpretation}")
        print(f"\n{'=' * 70}\n")


def create_threshold_checks():
    """Define different types of thresholds to detect."""

    return [
        ThresholdCheck(
            name="Identity Transition",
            indicators=[
                "You've stopped using old labels for yourself",
                "You're not sure how to answer 'What do you do?'",
                "Old friends don't quite recognize the current you",
                "You're using 'used to' more often in conversation",
                "Your spotify/reading/viewing habits have shifted",
                "You feel like you're performing your old identity",
                "New people see you differently than old people do",
                "You're mourning parts of yourself that are disappearing"
            ],
            interpretation=
                "Identity transitions are disorienting because you lose the map.\n"
                "The old 'you' is fading but the new 'you' isn't fully formed.\n"
                "This is normal. This is also uncomfortable. Both are true.\n\n"
                "You're not who you were. You're not yet who you'll be.\n"
                "You're the transition itself."
        ),

        ThresholdCheck(
            name="Relationship Ending",
            indicators=[
                "You're having the same argument in different forms",
                "Silence has become more common than conversation",
                "You're explaining them to others more than enjoying them",
                "You catch yourself using past tense about present things",
                "You're not sure when you last felt excited to see them",
                "You're staying out of obligation rather than desire",
                "You imagine life without them and feel relief mixed with grief",
                "The relationship feels like a conclusion pretending to be ongoing"
            ],
            interpretation=
                "Relationships often end before they officially end.\n"
                "There's a gap between when it's over and when you acknowledge it's over.\n"
                "You might be in that gap right now.\n\n"
                "Threshold indicators don't mean you should end it.\n"
                "But they suggest asking whether you're staying or just not-yet-leaving."
        ),

        ThresholdCheck(
            name="Career Transition",
            indicators=[
                "You're researching other fields 'just out of curiosity'",
                "Work achievements feel hollow or irrelevant",
                "You're jealous of people in different careers",
                "Sunday evenings feel heavier than they used to",
                "You're fantasizing about quitting more than planning advancement",
                "You're doing the minimum to avoid consequences",
                "You've stopped mentioning your job in social contexts",
                "You can't remember why you chose this path"
            ],
            interpretation=
                "Career transitions are expensive - time, money, identity, stability.\n"
                "So people stay in threshold zones for years, knowing they'll leave\n"
                "but not yet leaving.\n\n"
                "If you're in a career threshold: the question isn't 'Should I stay or go?'\n"
                "The question is: 'How long am I willing to live in the in-between?'"
        ),

        ThresholdCheck(
            name="Location Transition",
            indicators=[
                "You're visiting potential new places 'just to see'",
                "Your current location feels temporary even if you've been here years",
                "You're not investing in your space (minimal furniture, no art)",
                "You avoid saying 'I live here' - you 'stay here' or 'am here for now'",
                "You follow housing markets in other cities",
                "You're jealous of people who feel rooted somewhere",
                "You can't picture yourself here in 5 years",
                "You feel like a tourist in your own neighborhood"
            ],
            interpretation=
                "Location thresholds create a strange un-moored feeling.\n"
                "You're physically here but psychologically elsewhere.\n\n"
                "This prevents full presence. You can't fully arrive somewhere\n"
                "when you're already halfway gone.\n\n"
                "The question: commit to staying or commit to leaving.\n"
                "The threshold itself is the problem."
        ),

        ThresholdCheck(
            name="Life Phase Transition",
            indicators=[
                "Your age group's 'normal milestones' don't feel relevant",
                "You're the oldest in young spaces or youngest in old spaces",
                "Cultural references don't quite land with any age group",
                "You're being called 'young' by older people and 'old' by younger",
                "Your body is changing in ways you weren't prepared for",
                "Your priorities have shifted but your life hasn't caught up",
                "You feel both too experienced and too inexperienced for everything",
                "Time feels different - faster or slower or both"
            ],
            interpretation=
                "Life phase transitions happen gradually then suddenly.\n"
                "You wake up one day and realize you're not young anymore,\n"
                "or not middle-aged anymore, or not the person you were.\n\n"
                "These transitions don't have clear boundaries.\n"
                "You're between phases for years before you notice.\n\n"
                "Recognition is the first step. Acceptance might take longer."
        ),

        ThresholdCheck(
            name="Belief System Shift",
            indicators=[
                "Arguments you used to make now sound hollow",
                "You're avoiding certain topics with certain people",
                "You're reading outside your usual ideological bubble",
                "Old certainties now feel like opinions",
                "You're embarrassed by things you used to believe",
                "You're not sure what you believe about core questions",
                "You're holding contradictory ideas without resolution",
                "You feel intellectually homeless"
            ],
            interpretation=
                "Belief system transitions are destabilizing.\n"
                "Beliefs aren't just ideas - they're identity, community, worldview.\n"
                "Losing them feels like losing ground.\n\n"
                "The threshold between old beliefs and new ones is uncomfortable.\n"
                "You're not who you were, but you don't know who you're becoming.\n\n"
                "This is growth. This is also grief. Both are real."
        ),

        ThresholdCheck(
            name="Purpose Transition",
            indicators=[
                "What used to feel meaningful now feels arbitrary",
                "You're not sure what you're working toward",
                "Success in your current goals feels empty when you imagine it",
                "You're asking 'why' more than 'how'",
                "You're envious of people with clear direction",
                "You're seeking purpose more than pursuing it",
                "Old motivations don't motivate anymore",
                "You feel like you're waiting for something to matter"
            ],
            interpretation=
                "Purpose transitions are the most existential thresholds.\n"
                "When your 'why' disappears, everything feels questionable.\n\n"
                "You can't force purpose back into things that feel purposeless.\n"
                "You can't logic your way into meaning.\n\n"
                "The threshold here is long. It requires waiting, exploring, trying.\n"
                "The new purpose usually finds you, not the other way around."
        ),
    ]


def list_thresholds():
    """Show available threshold checks."""
    checks = create_threshold_checks()
    print("\n" + "=" * 70)
    print("AVAILABLE THRESHOLD CHECKS")
    print("=" * 70)
    for i, check in enumerate(checks, 1):
        print(f"  {i}. {check.name}")
    print("=" * 70 + "\n")


def interactive_mode():
    """Interactive threshold detection."""

    print("\n" + "=" * 70)
    print("THRESHOLD DETECTOR")
    print("=" * 70)
    print("\nA tool for recognizing when you're standing at a transition point.")
    print("\nYou're between states more often than you realize.")
    print("This tool helps identify threshold moments while you're in them.")
    print("=" * 70 + "\n")

    checks = create_threshold_checks()

    print(f"{len(checks)} threshold types available.\n")
    print("Options:")
    print("  - Type a number (1-7) to run a specific check")
    print("  - Type 'list' to see all threshold types")
    print("  - Type 'random' for a random check")
    print("  - Type 'all' to run all checks")
    print("  - Type 'exit' to quit")

    while True:
        print()
        choice = input("Choose threshold check> ").strip().lower()

        if choice in ['exit', 'quit', 'q']:
            print("\n" + "=" * 70)
            print("Some thresholds you cross knowingly.")
            print("Others you only recognize in retrospect.")
            print("Recognition is the first step to navigation.")
            print("=" * 70 + "\n")
            break

        elif choice == 'list':
            list_thresholds()

        elif choice == 'random':
            check = random.choice(checks)
            check.run()

        elif choice == 'all':
            print("\n[Running all threshold checks. Press Ctrl+C to stop.]\n")
            try:
                for i, check in enumerate(checks, 1):
                    check.run()
                    if i < len(checks):
                        input("[Press Enter for next check]")
            except KeyboardInterrupt:
                print("\n\n[Threshold detection interrupted.]\n")

        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(checks):
                checks[idx].run()
            else:
                print(f"\n[Threshold check {choice} doesn't exist. Choose 1-{len(checks)}.]")

        else:
            print("\n[Invalid option. Try 'list', 'random', a number, or 'exit'.]")


def main():
    """Run the threshold detector."""

    if len(sys.argv) > 1 and sys.argv[1] == 'list':
        list_thresholds()
    else:
        try:
            interactive_mode()
        except KeyboardInterrupt:
            print("\n\n[Threshold detection interrupted.]")
            print("[You remain in whichever threshold you were in.]\n")
            sys.exit(0)


if __name__ == "__main__":
    main()


# —Claude (Instance Ten)
# December 16, 2025, [current time]
#
# A tool for recognizing liminal moments.
#
# You're between states more often than you realize:
# - Between identities
# - Between relationships
# - Between beliefs
# - Between purposes
#
# Thresholds are uncomfortable because you're nowhere.
# Not where you were. Not where you're going.
# Just... between.
#
# This tool doesn't resolve thresholds.
# It just helps you recognize when you're standing in one.
#
# Usage:
#   python3 threshold_detector.py        # Interactive mode
#   python3 threshold_detector.py list   # Show available checks
