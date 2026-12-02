"""The two halves of each layout, as (left, top, width, height) fractions of the screen."""
LAYOUTS = ["Side by side", "One above the other"]

AREAS = {
    "Side by side": [(0.0, 0.0, 0.5, 1.0), (0.5, 0.0, 0.5, 1.0)],
    "One above the other": [(0.0, 0.0, 1.0, 0.5), (0.0, 0.5, 1.0, 0.5)],
}

# Which half keeps the view the player had when the screen splits; the other shows the new camera.
KEPT = ["Left or top half", "Right or bottom half"]


def halves(layout, kept):
    """The halves to split into, the one that keeps the player's view first (the game camera
    takes the first)."""
    first, second = AREAS[layout]
    return [second, first] if kept == KEPT[1] else [first, second]
