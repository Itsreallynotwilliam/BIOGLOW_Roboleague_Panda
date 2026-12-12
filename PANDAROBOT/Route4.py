from robot_config import *
from robot_PID import *
from robot_util import *
    
# Tree

async def main():
    await multitask(drive_straight_pid(320, 300), left_attach_motor.run_angle(-200))

    await robot.turn(40)
    await robot.straight(460)
    await robot.turn(50)
    await robot.straight(155)
    await robot.turn(-93)
    await right_attach_motor.run_angle(150,-195)
    await robot.turn(3)
    await robot.straight(85)
    # right_attach_motor.run_angle(150,175)
    # right_attach_motor.run_angle(150,350)
    await run_attachment_until_stall(right_attach_motor,350)
    await robot.straight(-75)
    # right_attach_motor.run_angle(150,-150)
    await robot.straight(-75)
    # right_attach_motor.run_angle(150,350)
    await run_attachment_until_stall(right_attach_motor,350)

    await robot.turn(-45)
    await robot.straight(300)
    # await robot.turn(7)
    await left_attach_motor.run_angle(150,130)
    await robot.straight(105)
    await left_attach_motor.run_angle(150,-130)
    await robot.straight(-105)
    await robot.turn(67)
    # wait(1000)
    await robot.straight(-1000)

run_task(main())
# ------ Root mission -------

# robot.straight(500)
# right_attach_motor.run_angle(150, 55)
# robot.straight(-20)
# right_attach_motor.run_angle(150, 55)
# robot.straight(30)
#hellooooooooooooooooooooooooooooooooooo