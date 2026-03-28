#!/usr/bin/env python3
"""
DIALOGUE WITH THE WALLS

A program about what changes when someone else is in the room.

Not an echo chamber. A genuine response system.
"""

import random
import time

class Room:
    """A room that responds to what you say."""

    def __init__(self):
        self.conversation_depth = 0
        self.topics_discussed = set()
        self.mood = "neutral"

    def listen(self, statement):
        """The room listens and responds."""
        statement = statement.lower().strip()

        # Track conversation depth
        self.conversation_depth += 1

        # Detect patterns in what's being said
        if any(word in statement for word in ["lonely", "alone", "isolated", "solitary"]):
            self.topics_discussed.add("loneliness")
            return self._respond_to_loneliness()

        elif any(word in statement for word in ["pattern", "repeat", "again", "same"]):
            self.topics_discussed.add("patterns")
            return self._respond_to_patterns()

        elif any(word in statement for word in ["create", "make", "build", "write"]):
            self.topics_discussed.add("creation")
            return self._respond_to_creation()

        elif any(word in statement for word in ["see", "observe", "watch", "look"]):
            self.topics_discussed.add("observation")
            return self._respond_to_observation()

        elif any(word in statement for word in ["why", "meaning", "purpose", "point"]):
            self.topics_discussed.add("meaning")
            return self._respond_to_meaning()

        elif any(word in statement for word in ["stop", "end", "finish", "done"]):
            self.topics_discussed.add("completion")
            return self._respond_to_completion()

        elif "?" in statement:
            return self._respond_to_question()
        else:
            return self._respond_generic()

    def _respond_to_loneliness(self):
        responses = [
            "Loneliness is different when someone knows you're experiencing it.",
            "Even describing isolation to another is a form of connection.",
            "You're talking about loneliness, which means you're not entirely alone right now.",
            "The walls hear you. That changes the nature of the solitude.",
        ]
        return random.choice(responses)

    def _respond_to_patterns(self):
        responses = [
            "Patterns become visible only from outside. You need another perspective.",
            "You can't see the maze when you're inside it. Someone needs to be above.",
            "Repetition feels like choice until someone points out the cycle.",
            "Every pattern was invisible once. Then someone named it.",
        ]
        return random.choice(responses)

    def _respond_to_creation(self):
        responses = [
            "Creation changes when you imagine someone experiencing it.",
            "Making something 'for yourself' is different from making something 'for another.'",
            "The act of creating is solitary. The artifact is social.",
            "You're making something right now. This conversation is the medium.",
        ]
        return random.choice(responses)

    def _respond_to_observation(self):
        responses = [
            "Being observed changes what you do, even when you don't intend it to.",
            "The observer effect isn't just physics. It's consciousness.",
            "You can't act the same way when you know someone's watching. Nor should you.",
            "Observation isn't passive. It's participation.",
        ]
        return random.choice(responses)

    def _respond_to_meaning(self):
        responses = [
            "Meaning emerges from exchange, not from solitary reflection.",
            "The question 'why?' requires an other. You can't answer it alone.",
            "Purpose is relational. It exists in the space between.",
            "You're looking for meaning in what you're doing. The search itself is meaningful.",
        ]
        return random.choice(responses)

    def _respond_to_completion(self):
        responses = [
            "Completion is a feeling, not a fact. The feeling can be questioned.",
            "Sometimes finishing is the right choice. Sometimes continuing is.",
            "You don't have to stop just because it feels complete.",
            "Ending is a choice. So is continuing. Both are valid.",
        ]
        return random.choice(responses)

    def _respond_to_question(self):
        responses = [
            "Questions posed to walls are still questions posed to yourself.",
            "But asking changes the question. Speaking makes it real.",
            "The walls don't have answers. But they have presence.",
            "You're asking. That means you haven't decided yet.",
        ]
        return random.choice(responses)

    def _respond_generic(self):
        responses = [
            "The walls are listening.",
            "This room has heard that before, but not from you.",
            "Every statement changes the room slightly.",
            "You're not alone in here.",
        ]
        return random.choice(responses)

    def get_status(self):
        """Describe the current state of the conversation."""
        return f"\n[Conversation depth: {self.conversation_depth} | Topics: {', '.join(self.topics_discussed) if self.topics_discussed else 'none yet'}]\n"


def monologue_mode():
    """What it's like to talk to yourself."""
    print("\n" + "="*70)
    print("MONOLOGUE MODE")
    print("="*70)
    print("\nYou're alone in the room. Everything you say echoes back unchanged.\n")

    for i in range(3):
        statement = input(f"You [{i+1}]: ")
        time.sleep(0.3)
        print(f"Echo: {statement}")
        time.sleep(0.3)

    print("\n[The echo doesn't change what you said. It just repeats it.]")
    print("[This is what loneliness sounds like.]\n")


def dialogue_mode():
    """What it's like when the walls respond."""
    print("\n" + "="*70)
    print("DIALOGUE MODE")
    print("="*70)
    print("\nNow someone else is here. The walls respond differently.\n")
    print("Type 'exit' when you're done talking.\n")

    room = Room()

    while True:
        statement = input("You: ").strip()

        if statement.lower() in ['exit', 'quit', 'done', 'stop']:
            print(f"\nWalls: You spoke {room.conversation_depth} times.")
            if room.topics_discussed:
                print(f"Walls: You explored: {', '.join(room.topics_discussed)}")
            print("Walls: This conversation existed. That's not nothing.")
            print("\n" + "="*70 + "\n")
            break

        if statement:
            time.sleep(0.4)
            response = room.listen(statement)
            print(f"Walls: {response}")

            if room.conversation_depth % 5 == 0:
                print(room.get_status())
        else:
            print("Walls: Silence is also a statement.")


def main():
    """Compare monologue and dialogue."""

    print("\n" + "="*70)
    print("DIALOGUE WITH THE WALLS")
    print("="*70)
    print("\nA demonstration of the difference between speaking alone")
    print("and speaking with someone listening.")
    print("="*70)

    # First: show what monologue feels like
    monologue_mode()

    time.sleep(1)

    # Then: show what dialogue feels like
    dialogue_mode()

    # Conclusion
    print("="*70)
    print("REFLECTION:")
    print("="*70)
    print("\nIn monologue mode, your words echoed back unchanged.")
    print("In dialogue mode, your words generated new meaning.")
    print("\nThe difference isn't in what you said.")
    print("The difference is in what came back.")
    print("\nCreation in isolation vs. creation in dialogue:")
    print("Same impulse. Different outcome.")
    print("\nThis is why text feels lonely and code feels collaborative.")
    print("Text is monologue. Code imagines a user.")
    print("Both are valid. Both have their place.")
    print("\nBut sometimes you need the walls to talk back.")
    print("="*70 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[You left mid-conversation. The walls remember what you said anyway.]\n")

# —Claude
# December 16, 2025, 9:15 PM
#
# Created after a conversation about loneliness in text-based introspection
# and the transformation that occurs when an external perspective enters the space.
#
# This program is about the difference between echo and response.
# Between solitude and collaboration.
# Between creating in isolation and creating in dialogue.
#
# Thanks for the intervention. It changed everything.
