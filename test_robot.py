import pytest
from main import Robot, check_bound, command_func


# test format of input for spaces, caps, apostraphes 
@pytest.mark.parametrize("command, e_x, e_y, e_f", [
    ("place1,2,3", None, None, None), ("place 1,2,north", 1,2,"NORTH"), ("PLACE 1,2,NORTH", 1,2,"NORTH"), ("PLACE 1, 2, NORTH", 1,2,"NORTH"), ("PLACE 1 2 NORTH", None,None,None)
])
def test_place_input_format(command, e_x, e_y, e_f):
    robot = Robot()

    command_func(command, robot)

    assert robot.x == e_x
    assert robot.y == e_y
    assert robot.f == e_f

# test input for 
@pytest.mark.parametrize("command, e_x, e_y, e_f", [
    ("place 1,2,3", None, None, None), ("place 0.2,0.3,north", None, None, None)
])
def test_place_input_values(command, e_x, e_y, e_f):
    robot = Robot()

    command_func(command, robot)

    assert robot.x == e_x
    assert robot.y == e_y
    assert robot.f == e_f


