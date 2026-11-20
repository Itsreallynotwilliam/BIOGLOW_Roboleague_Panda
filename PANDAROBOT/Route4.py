from robot_config import *
from robot_PID import *

def run_attachment_until_stall(motor,speed):
    motor.run(speed)
    while not motor.stalled():
        wait(10)


    motor.stop()


robot.straight(320)
robot.turn(40)
robot.straight(460)
robot.turn(50)
robot.straight(155)
robot.turn(-93)
right_attach_motor.run_angle(150,-195)
robot.turn(3)
robot.straight(85)
# right_attach_motor.run_angle(150,175)
# right_attach_motor.run_angle(150,350)
run_attachment_until_stall(right_attach_motor,350)
robot.straight(-75)
# right_attach_motor.run_angle(150,-150)
robot.straight(-75)
# right_attach_motor.run_angle(150,350)
run_attachment_until_stall(right_attach_motor,350)

robot.turn(-45)
robot.straight(300)
# robot.turn(7)
left_attach_motor.run_angle(150,130)
robot.straight(105)
left_attach_motor.run_angle(150,-130)
robot.straight(-105)
robot.turn(67)
# wait(1000)
robot.straight(-1000)

# ------ Root mission -------

# robot.straight(500)
# right_attach_motor.run_angle(150, 55)
# robot.straight(-20)
# right_attach_motor.run_angle(150, 55)
# robot.straight(30)