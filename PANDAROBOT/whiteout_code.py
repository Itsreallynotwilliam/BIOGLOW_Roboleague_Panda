from robot_config import *
from robot_PID import *

def whiteout(speed):
    while(color_sensor.color() == Color.WHITE):
        
        robot.drive(speed,0) #go straight for an undefined distance
    robot.stop()

