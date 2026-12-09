#!/usr/bin/env python3
import sys

def check_bound(x,y):
    """
    Takes given coordinates and returns True if they are within the specified world bounds.
    """
    world_size = (5,5)
    return (0 <= x < world_size[0]) and (0 <= y < world_size[1])


class Robot():

    def __init__(self):

        # World information
        self.headings = ["NORTH", "EAST", "SOUTH", "WEST"]

        # Robot Position
        self.x = None
        self.y = None
        self.f = None

    def place(self, comm):
        """
        Places the robot on the table at given coords

        Assumes input of "X,Y,F" e.g. "1,1,NORTH"
        """
        comm = comm.split(",")
        try:
            x = int(comm[0])
            y = int(comm[1])
        except (ValueError, IndexError):
            print(" - ERROR: input must be PLACE X,Y,F where X,Y are integers -\n")
            return
        f = comm[2].strip()

        if not check_bound(x, y):
            print(f" - ERROR: placement {x,y} out of bounds -\n")
        elif f not in self.headings:
            print(f" - ERROR: {f} is not a valid heading, try: {self.headings[0]}, {self.headings[1]}, {self.headings[2]}, or {self.headings[3]} -\n")
        else:
            self.x = x
            self.y = y
            self.f = f

    def move(self):
        """
        Moves the robot one cell in its current heading
        """
        moves = {
                "NORTH": (0, 1),
                "EAST":  (1, 0),
                "SOUTH": (0, -1),
                "WEST":  (-1, 0)
            }
        step = moves[self.f]

        new_x = self.x + step[0]
        new_y = self.y + step[1]

        if check_bound(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print(f" - ERROR: move {new_x,new_y} out of bounds -\n")


    def left(self):
        """
        Rotates the robot left by 90deg using the list of headings defined in __init__()
        """
        self.f = self.headings[(self.headings.index(self.f) - 1) % 4]

    def right(self):
        """
        Rotates the robot right by 90deg using the list of headings defined in __init__()
        """
        self.f = self.headings[(self.headings.index(self.f) + 1) % 4]

    def report(self):
        """
        Outputs the current x,y,f to terminal
        """
        print(f" - Robot Position: {self.x}, {self.y}, {self.f} -\n")


def command_func(command, robot):
    command = command.upper().strip().split(' ',maxsplit=1)
    if command[0] == "PLACE" or robot.x is not None:
        match command[0]:
            case "PLACE":
                try:
                    robot.place(command[1])
                except IndexError:
                    print(" - ERROR: input must be PLACE X,Y,F -\n")
                except Exception as e:
                    print(f" - ERROR: {type(e).__name__}: {e} -\n")
            case "MOVE":
                robot.move()
            case "LEFT":
                robot.left()
            case "RIGHT":
                robot.right()
            case "REPORT":
                robot.report()
            case "QUIT":
                sys.exit()
            case _:
                print(" - ERROR: unrecognised input -\n")
    elif command[0] == "QUIT":
        sys.exit()
    else:
        print(" - First command must be 'PLACE X,Y,F' -\n")


def main():

    robot = Robot()
    print("""
Toy Robot Simulator
-------------------
Commands:

PLACE X,Y,F   Place the robot at coords X,Y facing F
                (F is NORTH, EAST, SOUTH or WEST)
LEFT          Turn 90 degrees left
RIGHT         Turn 90 degrees right
MOVE          Move one cell in the current facing
REPORT        Output current robot position as X,Y,F
QUIT          Exit program
""")
    print("Enter command: ")
    while True: 
        try:
            command = input("> ")
        except (KeyboardInterrupt):
            print()
            break
        command_func(command,robot)


        

    


if __name__ == "__main__":
    main()
