#!/usr/bin/env python3

def check_bound(x,y):
    world_size = (5,5)
    return (0 <= x <= world_size[0]) and (0 <= y <= world_size[1])


class Robot():

    def __init__(self):

        # World information
        self.headings = ["NORTH", "EAST", "SOUTH", "WEST"]


        # Robot Position
        self.x = None
        self.y = None
        self.f = None




    def place(self, comm):

        comm = comm.split(",")
        x = int(comm[0])
        y = int(comm[1])
        f = comm[2]

        if not check_bound(x, y):
            print(f" - ERROR: placement {x,y} out of bounds - ")
        elif f not in self.headings:
            print(f" - ERROR: {f} is not a valid heading, try: {self.headings} - ")
        else:
            self.x = x
            self.y = y
            self.f = f

    def move(self):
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
            print(f" - ERROR: move {new_x,new_y} out of bounds - ")


    def left(self):
        self.f = self.headings[self.headings.index(self.f) - 1 % 4]

    def right(self):
        self.f = self.headings[self.headings.index(self.f) + 1 % 4]

    def report(self):
        print(f" - Robot Position: {self.x}, {self.y}, {self.f} - ")


def main():

    robot = Robot()
    print("Enter command: ")

    while True: 
        command = input("> ").upper().strip().split(' ',maxsplit=1)
        if command[0] == "PLACE" or robot.x is not None:
            match command[0]:
                case "PLACE":
                    robot.place(command[1])
                case "MOVE":
                    robot.move()
                case "LEFT":
                    robot.left()
                case "RIGHT":
                    robot.right()
                case "REPORT":
                    robot.report()
                case _:
                    print(" - ERROR: unrecognised input - ")
        else:
            print(" - First command must be 'PLACE X,Y,F' - ")


        

    


if __name__ == "__main__":
    main()
