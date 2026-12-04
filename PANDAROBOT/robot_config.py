from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor,ColorDistanceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch, multitask, run_task


hub = PrimeHub()                                              #setting the hub to PrimeHub

# ---------------- MAHORAGA ----------------
# left_motor = Motor(Port.A, Direction.COUNTERCLOCKWISE)        #Left Motor
# right_motor = Motor(Port.D)                                   #Right Motor 
# right_attach_motor = Motor(Port.F)
# left_attach_motor = Motor(Port.B)
# color_sensor = ColorSensor(Port.E)
# ---------------- MAHORAGA ----------------


# ----------------- PANDA -----------------
left_motor = Motor(Port.D, Direction.COUNTERCLOCKWISE)        #Left Motor
right_motor = Motor(Port.F)                                   #Right Motor 
right_attach_motor = Motor(Port.E)
left_attach_motor = Motor(Port.B)
color_sensor = ColorSensor(Port.C)
# ----------------- PANDA -----------------

robot = DriveBase(                                            #Setting robot parameters
    left_motor,
    right_motor,
    wheel_diameter = 56,
    axle_track = 112
)

#setting speed for robot
robot.settings(
    straight_speed = 400,
    straight_acceleration=750,
    turn_acceleration=150,
    turn_rate=750,
)