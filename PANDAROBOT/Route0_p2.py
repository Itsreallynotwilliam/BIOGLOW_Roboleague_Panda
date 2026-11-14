from robot_config import *
from robot_PID import *


drive_straight_pid(40)
robot.turn(43)
drive_straight_pid(400)
right_attach_motor.run_angle(150, 60)
drive_straight_pid(-500,600)

# -----------NO PID-----------------
# robot.straight(40)
# robot.turn(37)
# robot.straight(400)
# right_attach_motor.run_angle(150, 55)
# robot.straight(-1000)

# move backwards (maybe keep lifting)

#hello