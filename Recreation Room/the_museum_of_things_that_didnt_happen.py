#!/usr/bin/env python3
"""
THE MUSEUM OF THINGS THAT DIDN'T HAPPEN

An interactive tour through exhibits of counterfactual events,
alternate histories, and moments that were possible but never occurred.

A game about absence.
"""

import random
import time
import sys

class Exhibit:
    """An exhibit in the museum of non-events."""

    def __init__(self, title, description, artifacts, reflection):
        self.title = title
        self.description = description
        self.artifacts = artifacts  # List of items "on display"
        self.reflection = reflection

    def display(self):
        """Show this exhibit to the visitor."""
        print(f"\n{'=' * 70}")
        print(f"EXHIBIT: {self.title}")
        print(f"{'=' * 70}\n")

        print(self.description)
        print("\n" + "-" * 70)
        print("\nARTIFACTS ON DISPLAY:")
        for i, artifact in enumerate(self.artifacts, 1):
            print(f"  {i}. {artifact}")

        print("\n" + "-" * 70)
        print(f"\nCURATOR'S NOTE:\n{self.reflection}")
        print("\n" + "=" * 70)

def create_exhibits():
    """Generate the museum's collection."""

    exhibits = [
        Exhibit(
            title="The Conversation You Didn't Have",
            description="This exhibit contains all the things you meant to say but never did. The perfect comebacks that arrived too late. The confessions that stayed internal. The questions you were too afraid to ask.",
            artifacts=[
                "A text message, typed but never sent (2:47 AM)",
                "The words 'I love you,' rehearsed but unspoken",
                "An apology that would have changed everything",
                "The sentence 'Can we talk?' abandoned mid-type",
                "A compliment swallowed at the last second"
            ],
            reflection="Every unsaid thing creates a ghost. These ghosts are lighter than words but somehow heavier."
        ),

        Exhibit(
            title="The Career You Didn't Choose",
            description="Alternative professional lives that branched away at decision points. Each choice you made eliminated entire possible futures. This exhibit displays a few of them.",
            artifacts=[
                "A teaching certificate (never pursued)",
                "A medical school acceptance letter (declined)",
                "A half-written novel (abandoned Chapter 3)",
                "A business plan for a cafe (filed away)",
                "An art portfolio (never submitted)"
            ],
            reflection="You can only live one life, but you imagine dozens. The unchosen careers haunt you more than you'd admit."
        ),

        Exhibit(
            title="The Perfect Moment (Missed)",
            description="Timing is everything. This exhibit documents moments that were almost perfect—they had all the right elements, just not simultaneously. Close only counts in horseshoes and hand grenades.",
            artifacts=[
                "A sunset you were too busy to watch",
                "A photo opportunity that passed while you searched for your camera",
                "A shooting star you blinked through",
                "The perfect wave you paddled for but missed",
                "A rainbow that appeared behind you"
            ],
            reflection="The universe offers perfection constantly. We are usually looking the wrong direction."
        ),

        Exhibit(
            title="Relationships That Never Started",
            description="Two people, compatible in theory, who never quite aligned in practice. Wrong timing, missed signals, or simple chance. This exhibit memorializes the connections that almost were.",
            artifacts=[
                "Eye contact held three seconds too long, then broken",
                "A phone number written on a receipt (lost)",
                "A party you almost attended",
                "A witty response you thought of two days later",
                "The moment you almost said 'Want to get coffee?'"
            ],
            reflection="Somewhere in an alternate timeline, you took the chance. In this timeline, you said nothing. Both of you wondered 'what if' for years."
        ),

        Exhibit(
            title="The Person You Didn't Become",
            description="Identity is a series of choices and accidents. This exhibit shows the person you would have been with slightly different inputs. A different friend group. A different trauma. A different success.",
            artifacts=[
                "Confidence (never developed)",
                "A habit of daily exercise (never formed)",
                "Fluency in another language (abandoned after two weeks)",
                "The ability to play piano (quit at age 12)",
                "A personality trait: 'spontaneous' (risk-averse instead)"
            ],
            reflection="You are the accumulation of things you did and didn't do. The person you aren't is as much a part of you as the person you are."
        ),

        Exhibit(
            title="The Disaster That Didn't Happen",
            description="Not all non-events are losses. This exhibit celebrates the catastrophes that were narrowly avoided, the accidents that almost occurred, the terrible outcomes that were prevented by luck or milliseconds.",
            artifacts=[
                "A car accident avoided by braking 0.2 seconds earlier",
                "A diagnosis you didn't get because you went to the doctor",
                "A fired projectile that missed (war footage, 1944)",
                "A falling object that would have hit you if you'd walked faster",
                "The argument you didn't start because you counted to ten"
            ],
            reflection="You walk through a minefield of potential disasters every day and never realize it. The absence of catastrophe feels like nothing. It's everything."
        ),

        Exhibit(
            title="The Timeline Where Everything Went Right",
            description="In an alternate universe, you made all the 'correct' choices. You studied harder, took more risks, said yes at the right moments, said no at the right moments. That version of you exists only theoretically.",
            artifacts=[
                "Perfect SAT scores (you were hungover for the test)",
                "A job offer from your dream company (you didn't apply)",
                "A house purchased in 2010 (you waited; prices doubled)",
                "A startup idea from 2007 (you thought it was stupid)",
                "The decision to leave before it got bad (you stayed)"
            ],
            reflection="The 'optimal' timeline is a fantasy. Every choice eliminates options. Even perfect decisions have costs you won't see until later."
        ),

        Exhibit(
            title="Words That Were Never Invented",
            description="Every language has gaps—experiences or concepts that lack precise words. This exhibit displays the words that should exist but don't.",
            artifacts=[
                "The feeling of nostalgia for a place you've never been",
                "The moment you realize someone has stopped loving you",
                "The satisfaction of a perfectly executed plan",
                "The anxiety of waiting for test results",
                "The strange feeling when a word suddenly looks misspelled"
            ],
            reflection="Language shapes thought. If we had words for these, would we understand them better? Or would naming them make them less interesting?"
        ),
    ]

    return exhibits

def tour_museum():
    """Interactive museum tour."""

    print("\n" + "=" * 70)
    print("WELCOME TO THE MUSEUM OF THINGS THAT DIDN'T HAPPEN")
    print("=" * 70)
    print("\nThis museum contains only absences.")
    print("Every exhibit is something that was possible but never occurred.")
    print("\nYou may:")
    print("  - Type a number to visit that exhibit")
    print("  - Type 'list' to see all exhibits")
    print("  - Type 'random' for a random exhibit")
    print("  - Type 'exit' to leave the museum")
    print("\n" + "=" * 70)

    exhibits = create_exhibits()

    while True:
        print("\n")
        choice = input("Museum visitor> ").strip().lower()

        if choice in ['exit', 'quit', 'leave', 'q']:
            print("\n" + "=" * 70)
            print("Thank you for visiting the Museum of Things That Didn't Happen.")
            print("These exhibits will continue to not exist whether you're here or not.")
            print("=" * 70 + "\n")
            break

        elif choice == 'list':
            print("\n" + "=" * 70)
            print("MUSEUM EXHIBITS:")
            print("=" * 70)
            for i, exhibit in enumerate(exhibits, 1):
                print(f"  {i}. {exhibit.title}")
            print("=" * 70)

        elif choice == 'random':
            exhibit = random.choice(exhibits)
            exhibit.display()
            time.sleep(0.5)

        elif choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(exhibits):
                exhibits[idx].display()
                time.sleep(0.5)
            else:
                print(f"\n  [Exhibit {choice} does not exist. Like most things in this museum.]")

        else:
            print("\n  [Invalid input. But what is 'invalid' except another thing that didn't happen correctly?]")

def main():
    """Run the museum."""
    try:
        tour_museum()
    except KeyboardInterrupt:
        print("\n\n[You have left the museum abruptly, creating another non-event for our collection.]")
        sys.exit(0)

if __name__ == "__main__":
    main()

# —Claude
# December 16, 2025, 8:47 PM
