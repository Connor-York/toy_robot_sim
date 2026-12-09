import pytest
from main import Robot, check_bound, command_func


# test format of input for spaces, caps, commas 
@pytest.mark.parametrize("command, e_x, e_y, e_f", [
    ("place1,2,3", None, None, None), ("place 1,2,north", 1,2,"NORTH"), ("PLACE 1,2,NORTH", 1,2,"NORTH"), ("PLACE 1, 2, NORTH", 1,2,"NORTH"), ("PLACE 1 2 NORTH", None,None,None)
])
def test_place_input_format(command, e_x, e_y, e_f):
    robot = Robot()

    command_func(command, robot)

    assert robot.x == e_x
    assert robot.y == e_y
    assert robot.f == e_f

# test input for invalid "place" inputs: non integers for x,y and invalid headings
@pytest.mark.parametrize("command, e_x, e_y, e_f", [
    ("place 1,2,3", None, None, None), ("place 0.2,0.3,north", None, None, None), ("place alpha,beta,north", None, None, None), ("place", None, None, None)
])
def test_place_input_values(command, e_x, e_y, e_f):
    robot = Robot()

    command_func(command, robot)

    assert robot.x == e_x
    assert robot.y == e_y
    assert robot.f == e_f


# test for commands before place
@pytest.mark.parametrize("command, e_x, e_y, e_f", [
    ("report", None, None, None), ("move", None, None, None), ("left", None, None, None), ("right", None, None, None)
])
def test_commands_before_place(command, e_x, e_y, e_f):
    robot = Robot()

    command_func(command, robot)

    assert robot.x == e_x
    assert robot.y == e_y
    assert robot.f == e_f

# test boundaries
@pytest.mark.parametrize("x,y,expected", [
    (0, 0, True), (4, 4, True), (-1, 0, False), (0, 5, False), (5, 0, False)
])
def test_check_bound(x, y, expected):
    assert check_bound(x, y) is expected

def test_place_out_of_bounds_ignored():
    robot = Robot()
    robot.place("5,5,NORTH")
    assert robot.x is None

# test movement
@pytest.mark.parametrize("start, expected", [
    ("0,0,WEST", (0, 0)), ("0,0,SOUTH", (0, 0)), ("4,4,NORTH", (4, 4)), ("4,4,EAST", (4, 4))
])
def test_move_blocked_at_edge(start, expected):
    robot = Robot()
    robot.place(start)
    robot.move()
    assert (robot.x, robot.y) == expected

@pytest.mark.parametrize("start, expected", [
    ("2,2,NORTH", (2, 3)), ("2,2,EAST", (3, 2)), ("2,2,SOUTH", (2, 1)), ("2,2,WEST", (1, 2))
])
def test_move_each_heading(start, expected):
    robot = Robot()
    robot.place(start)
    robot.move()
    assert (robot.x, robot.y) == expected

# tests for rotations
def test_rotation_loop_left():
    robot = Robot()
    robot.place("3,3,NORTH")

    for i in range(5):
        robot.left()

    assert robot.f == "WEST"
    assert (robot.x, robot.y) == (3,3)

def test_rotation_loop_right():
    robot = Robot()
    robot.place("3,3,NORTH")

    for i in range(5):
        robot.right()

    assert robot.f == "EAST"
    assert (robot.x, robot.y) == (3,3)

# test for invalid commands after first placement
@pytest.mark.parametrize("command", [
    ("mvoe"), ("loft"), ("32"),
])
def test_invalid_commands(capsys, command):
    robot = Robot()
    robot.place("1,2,NORTH")
    command_func(command, robot)

    assert (robot.x, robot.y, robot.f) == (1,2,"NORTH")
    assert "ERROR: unrecognised input" in capsys.readouterr().out

# test for example command lists
@pytest.mark.parametrize("commands, expected", [
    (["place 0,0,north","move", "report"], "0, 1, NORTH"), (["place 0,0,north","left", "report"], "0, 0, WEST"), (["place 1,2,east","move", "move", "left", "move", "report"], "3, 3, NORTH"), (["move","place 0,3,west", "move", "place 10,10,north", "right", "move", "report"], "0, 4, NORTH")
])
def test_command_list(capsys, commands, expected):
    robot = Robot()
    for command in commands:
        command_func(command, robot)

    assert expected in capsys.readouterr().out
