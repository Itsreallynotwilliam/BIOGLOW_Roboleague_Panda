from robot_config import *
from robot_PID import *

def run_attachment_until_stall(motor,speed):
    motor.run(speed)
    while not motor.stalled():
        wait(10)


    motor.stop()

# ------------------- MAIN PROGRAM -------------------


# drive_straight_pid(500, 200)
left_attach_motor.run_angle(200,100)
robot.straight(288)
robot.turn(-10)
left_attach_motor.run_angle(400,74) #ports or off -45 its up and 45 is down mr william pls fix it
robot.straight(-14)
left_attach_motor.run_angle(200,-20)
robot.turn(-3)
wait(1000)
robot.straight(20)
wait(250)
robot.straight(10)
left_attach_motor.run_angle(10,-50) #lifting solar panel
# left_attach_motor.run_angle(300,-60)
run_attachment_until_stall(left_attach_motor,-200)
robot.straight(-90)
# left_attach_motor.run_angle(300,-90)
robot.turn(90)


robot.straight(580) #to mushroom
robot.turn(-5)
left_attach_motor.run_angle(300,140) #
robot.turn(24)
robot.straight(20)
left_attach_motor.run_angle(450,-140)
run_attachment_until_stall(left_attach_motor,-500)
robot.straight(20)
# right_attach_motor.run_angle(300,-120)




robot.settings( ## Adjusting speed to be faster
straight_speed = 400,
straight_acceleration=750,
turn_acceleration=250,
turn_rate=750,
)


robot.turn(70)
left_attach_motor.run_angle(250,160)
robot.straight(110)
left_attach_motor.run_angle(500,-180) #forest elder tree stick up


robot.turn(-43)
robot.straight(100)
right_attach_motor.run_angle(250,-180)
robot.straight(-200)


# robot.turn(-20) ## turn and go back
# robot.straight(-650)
# robot.turn(15)
# left_attach_motor.run_angle(300,-40)
# robot.straight(26)
# robot.turn(25)
# robot.straight(-100)
# robot.turn(-5)
# robot.settings(
# straight_speed = 1000,
# straight_acceleration=1525,
# turn_acceleration=150,
# turn_rate=750,
# )
# robot.straight(-200)
# robot.straight(700)
# robot.turn
# robot.turn(-65)
# robot.straight(380)
# robot.turn(85)
# robot.straight(-20)
# robot.settings(
# straight_speed = 200,
# straight_acceleration=750,
# turn_acceleration=150,
# turn_rate=750,
# )
# robot.turn(15)
#robot.straight(500)

