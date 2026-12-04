from robot_config import *
from robot_PID import *
from robot_util import *


# Pushing the red thing to raise the drone
whiteout(500)
# run_task( mtk(robot.straight(470),right_attach_motor.run_angle(100, 100) ) )
robot.straight(470)
# run_attachment_until_stall(right_attach_motor,360)

# add code to stall
robot.straight(-50)
robot.straight(30)
robot.turn(-65)
robot.settings(
    straight_speed = 400,
    straight_acceleration=400,
    turn_acceleration = 200,
    turn_rate=400,
)
robot.turn(10)
robot.straight(50)
robot.turn(-7)
robot.settings(
    straight_speed = 400,
    straight_acceleration = 400,
    turn_acceleration=300,
    turn_rate = 300,
)
robot.turn(-30)
robot.straight(30)
robot.turn(-70)
robot.turn(67)
robot.straight(-180) #moving out from M1
robot.turn(-90)
robot.straight(-167)


# robot.straight(30)
# robot.turn(-5)
# robot.straight(5)
# robot.turn(-30)

# robot.straight(20)
# robot.turn(30)


# robot.turn(-50)
# robot.straight(200)
# robot.turn(7)
# robot.straight(150)

#The buckwheat and going to R base
robot.straight(300)
robot.turn(60)
# robot.turn(20)
# robot.turn(-90)
# robot.straight(10)
# robot.straight(90)
robot.straight(150)
left_attach_motor.run_angle(267,140)
robot.straight(-60)
left_attach_motor.run_angle(150,-150)
robot.straight(-10)
left_attach_motor.run_angle(150,-17)
#finishes mission 13 (arm comes back up)

robot.turn(30)
robot.straight(180)
# robot.turn(15) #just changed from 25
robot.turn(-20)

robot.straight(50)
left_attach_motor.run_angle(150,167)


# robot.straight(110)
robot.turn(8)
robot.straight(110)#changed from 120
left_attach_motor.run_angle(50,-100)#does seed (comes back up)
robot.turn(-67)
robot.straight(400)

robot.turn(15)

robot.settings(
    straight_speed = 200,
    straight_acceleration = 200,
    turn_acceleration = 200,
    turn_rate=300,
)

robot.straight(300)
# whiteout(200)


robot.settings(
    straight_speed = 400,
    straight_acceleration=400,
    turn_acceleration=200,
    turn_rate=300,
)

robot.straight(-67)
robot.turn(50)
right_attach_motor.run_angle(150,-100)
robot.turn(45)
robot.straight(-67)
right_attach_motor.run_angle(150,-40)
robot.straight(150)
robot.straight(-167)
right_attach_motor.run_angle(150,100)
# robot.turn(-45)
# robot.straight(200)
robot.turn(-40)
robot.straight(500)
robot.turn(20)
robot.straight(670)
#hello