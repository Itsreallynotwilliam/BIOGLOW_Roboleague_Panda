
from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor, ColorDistanceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask

# Hub
hub = PrimeHub()

# Drive motors
left_motor = Motor(Port.D, Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.F)

# Attachment motors
right_attach_motor = Motor(Port.E)
left_attach_motor = Motor(Port.B)

# DriveBase
robot = DriveBase(
    left_motor,
    right_motor,
    wheel_diameter=56,
    axle_track=112
)

# Default settings
robot.settings(
    straight_speed=400,
    straight_acceleration=750,
    turn_rate=300,
    turn_acceleration=150
)
