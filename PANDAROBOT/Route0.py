from robot_config import *
from robot_PID import *


def run_attachment_until_stall(motor,speed):
    motor.run(speed)
    while not motor.stalled():
        wait(10)


    motor.stop()

drive_straight_pid(420,200)
# robot.straight(420)
run_attachment_until_stall(left_attach_motor,200)
drive_straight_pid(-100,500)
robot.straight(-100)

left_attach_motor.run_angle(150,-135)
wait(200)
drive_straight_pid(150)
# await multitask(
#     drive_straight_pid(150)
#     left_attach_motor.run_angle(150,135))
run_attachment_until_stall(left_attach_motor,200)
drive_straight_pid(-500,900)
# left_attach_motor.run_angle(150,-200)
# wait(200)
