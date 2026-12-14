import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.split import Split, SplitSide, SplitType

keyboard = KMKKeyboard()
keyboard.debug_enabled = True

# Change to False on the right half
LEFT = True

# Placeholder matrix pins
keyboard.row_pins = (
    board.GP2, board.GP3, board.GP4,
    board.GP5, board.GP6
)

keyboard.col_pins = (
    board.GP7, board.GP8, board.GP9,
    board.GP10, board.GP11, board.GP12,
    board.GP13, board.GP14, board.GP15,
    board.GP16
)

keyboard.diode_orientation = DiodeOrientation.COL2ROW

split = Split(
    split_type=SplitType.UART,
    split_side=SplitSide.LEFT if LEFT else SplitSide.RIGHT,
    split_target_left=True,
    split_flip=False,
    data_pin=board.GP1 if LEFT else board.GP0,
    uart_flip=True,
)

keyboard.modules.append(split)

n = len(keyboard.row_pins) * len(keyboard.col_pins)

keyboard.coord_mapping = tuple(range(n * 2))
keyboard.keymap = [
    [KC.A] * n + [KC.B] * n
]

if __name__ == "__main__":
    keyboard.go()