from robot_config import *
from robot_PID import *

def run_attachment_until_stall(motor,speed):
    motor.run(speed)
    while not motor.stalled():
        wait(10)


    motor.stop()

drive_straight_pid(40)
robot.turn(43)
drive_straight_pid(390)
right_attach_motor.run_angle(150, 60)
robot.straight(-600)

# drive_straight_pid(-500,600)

print("Voltage (mV):", hub.battery.voltage())

# -----------NO PID-----------------
# robot.straight(40)
# robot.turn(37)
# robot.straight(400)
# right_attach_motor.run_angle(150, 55)
# robot.straight(-1000)

# move backwards (maybe keep lifting)

#hello