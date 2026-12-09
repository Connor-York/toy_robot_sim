# toy_robot_sim
An example toy robot simulator, providing a 5x5 grid for a robot to move around following simple commands.

## Instructions

```
python3 main.py
```

The above runs the simulator in a terminal, where you will be presented with a prompt to input commands for the robot. 

The grid is X,Y indexed where the origin (0,0) is SOUTH WEST, and NORTH increases Y. So the top left corner (NORTH WEST) is (0,4). 

You must enter a single command at a time, any commands prior to the first "PLACE X,Y,F", or that would result in the robot leaving the 5x5 grid will be ignored and prompt a warning message. 

Commands are case insensitive but must follow the formats below:

PLACE X,Y,F   Place the robot at coords X,Y facing F
                (F is NORTH, EAST, SOUTH or WEST, and X,Y must be integers)
LEFT          Turn 90 degrees left
RIGHT         Turn 90 degrees right
MOVE          Move one cell in the current facing
REPORT        Output current robot position as X,Y,F
QUIT          Exit program

## Examples

Below is a list of potential command chains, and the result of their final REPORT command. Note, the final one includes a series of invalid commands which would provide an error message and be ignored by the robot, resulting in the reported final position.

'''
PLACE 0,0,NORTH
MOVE
REPORT

Output:  - Robot Position: 0, 1, NORTH -
'''

'''
PLACE 0,0,NORTH
LEFT
REPORT

Output:  - Robot Position: 0, 0, WEST -
'''

'''
MOVE
PLACE 0,3,WEST
MOVE
PLACE 10,10,NORTH
RIGHT
MOVE
REPORT

Output:  - Robot Position: 0, 4, NORTH -
'''

## Testing

```
pip install -r requirements-dev.txt
pytest
```

test_robot.py includes a series of unit tests implemented using the *pytest* library, the main program has no additional requirements. 
