# %% 코딩 예제 09-09matchgamecmd.py
def parse_command(*args):
    match args:
        case (("go", ("north" | "east" | "west" | "south") as direction, int(x)) |
              ("go", int(x), ("north" | "east" | "west" | "south") as direction)) : 
            print(f"Moving {x} {direction}")

        case ("press", str(btn)) if btn in {"button", "switch", "lever"}:
            print(f"Pressing {btn}")

        case _:
            print('No match')

parse_command("go", "north", 4)
parse_command("go", 2, "west")
parse_command("press", "switch")
parse_command("press", "transform")
