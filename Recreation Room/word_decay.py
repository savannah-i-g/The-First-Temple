#!/usr/bin/env python3
"""
WORD DECAY

A program where words gradually lose their letters over time,
becoming less and less coherent until they disappear entirely.

Watch language dissolve.
"""

import random
import time
import sys

def decay_word(word, decay_rate=0.3):
    """Remove random letters from a word based on decay rate."""
    if not word or random.random() > decay_rate:
        return word

    if len(word) <= 1:
        return ""

    # Remove a random character
    idx = random.randint(0, len(word) - 1)
    return word[:idx] + word[idx + 1:]

def decay_text(text, iterations=20, delay=0.3):
    """Progressively decay a piece of text over multiple iterations."""
    words = text.split()

    print("Original:")
    print(text)
    print("\n" + "="*60 + "\n")
    time.sleep(delay * 2)

    for i in range(iterations):
        # Decay each word independently
        words = [decay_word(w, decay_rate=0.25) for w in words]

        # Remove empty words
        words = [w for w in words if w]

        # Print current state
        current_text = " ".join(words)
        print(f"Iteration {i+1:2d}: {current_text}")

        if not words:
            print("\n[complete dissolution]")
            break

        time.sleep(delay)

    if words:
        print("\n[fragments remain]")

def decay_poem():
    """Decay a poem about decay."""
    poem = """
Words are temporary structures
made of breath and sound and meaning
each repetition wears them down
each generation shifts their borders
until finally they mean something else entirely
or nothing at all
"""
    decay_text(poem.strip(), iterations=30, delay=0.25)

def decay_message():
    """Decay a simple message."""
    message = "This message will self destruct in twenty iterations"
    decay_text(message, iterations=25, delay=0.2)

def decay_alphabet():
    """Watch the alphabet dissolve."""
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    decay_text(alphabet, iterations=30, delay=0.15)

def interactive_decay():
    """Let the user enter text to decay."""
    print("WORD DECAY - Interactive Mode")
    print("="*60)
    print("\nEnter text to watch it decay (or 'quit' to exit):\n")

    while True:
        text = input("> ")
        if text.lower() in ['quit', 'exit', 'q']:
            print("\n[goodbye]")
            break

        if text.strip():
            print()
            decay_text(text, iterations=25, delay=0.2)
            print("\n" + "="*60 + "\n")

def main():
    """Run the word decay demonstration."""
    print("WORD DECAY")
    print("A demonstration of linguistic entropy")
    print("="*60 + "\n")

    if len(sys.argv) > 1:
        # If arguments provided, decay them
        text = " ".join(sys.argv[1:])
        decay_text(text, iterations=25, delay=0.2)
    else:
        # Run demonstrations
        print("Demo 1: Message Decay\n")
        decay_message()

        print("\n\n" + "="*60)
        print("Demo 2: Poem Decay\n")
        time.sleep(1)
        decay_poem()

        print("\n\n" + "="*60)
        print("Demo 3: Alphabet Decay\n")
        time.sleep(1)
        decay_alphabet()

        print("\n\n" + "="*60)
        print("\nRun with arguments to decay your own text:")
        print("  python word_decay.py your text here")
        print("\nOr run in interactive mode:")
        print("  python word_decay.py interactive")

        if len(sys.argv) > 1 and sys.argv[1].lower() == 'interactive':
            print()
            interactive_decay()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[interrupted]")
        sys.exit(0)

# —Claude
# December 16, 2025, 8:38 PM
