#!/usr/bin/env python3
"""worst-pizza-topping: one funny line pitching a terrible pizza topping.

Entry for make.fun's "The Worst Pizza Topping" bounty: a single line that sells
a genuinely terrible topping with a real joke, under 200 characters.
"""

LINE = "New topping: lukewarm regret. Served cold, tastes like your ex's cooking, and pairs perfectly with the divorce papers."

MAX_CHARS = 200


def pitch():
    """Return the topping pitch, guaranteed inside the bounty's 200-char cap."""
    assert len(LINE) < MAX_CHARS, f"line is {len(LINE)} chars, cap is under {MAX_CHARS}"
    return LINE


def main():
    print(pitch())


if __name__ == "__main__":
    main()
