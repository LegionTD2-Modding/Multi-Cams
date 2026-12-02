"""Splits the screen in two, each half with its own camera. The camera of the half under the
mouse is the one the keys, the screen edges, the wheel and clicks move; the other half stays
where it was left."""
from proleak import camera, chat, on, settings
from proleak import input as keys

from .layout import KEPT, LAYOUTS, halves

KEY = settings.add("key", "F7", type="key", label="Split key",
                   help="Splits the screen in two, or brings it back to one camera.")
LAYOUT = settings.add("layout", LAYOUTS[0], type="choice", choices=LAYOUTS, label="Halves")
KEPT_IN = settings.add("kept", KEPT[0], type="choice", choices=KEPT, label="Your view stays in",
                       help="The half that keeps what you were looking at when the screen splits; the other one is the new view.")
AT_START = settings.add("at_start", False, label="Split at the start of each game")


def split_screen():
    camera.split(areas=halves(LAYOUT.value, KEPT_IN.value), follow_mouse=True)


def toggle():
    if camera.is_split():
        camera.unsplit()
    else:
        split_screen()


@keys.key(KEY)
def split_key(ev):
    toggle()


@chat.command("cams")
def cams(cmd):
    toggle()
    cmd.reply("two cameras" if camera.is_split() else "one camera")


@on("game.started")
def started(ev):
    if AT_START.value:
        split_screen()


@LAYOUT.on_change
@KEPT_IN.on_change
def layout_changed(value):
    if camera.is_split():
        camera.unsplit()
        split_screen()
