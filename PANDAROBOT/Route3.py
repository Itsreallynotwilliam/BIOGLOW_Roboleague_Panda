from robot_config import *
from robot_PID import *
from robot_util import *

# Flip up vine
run_task(drive_straight_pid(200,200))
# robot.straight(200)
robot.turn(40)
run_task(drive_straight_pid(290,200))
# robot.straight(290)
robot.turn(20)  
left_attach_motor.run_angle(400,50)
run_task(drive_straight_pid(310,250))
# robot.straight(300)
robot.turn(-50)
robot.straight(150)
# Katydid leaf
left_attach_motor.run_angle(400,-3000)                         #still in testing
left_attach_motor.run_angle(400,100)

left_attach_motor.run_angle(400,1000)
run_task(drive_straight_pid(-150,200))
# robot.straight(-150)
robot.turn(30)
run_task(drive_straight_pid(-600,900))
# robot.straight(-400)