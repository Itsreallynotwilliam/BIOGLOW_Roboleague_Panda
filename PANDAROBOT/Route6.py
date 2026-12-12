# --------------------- IMPORTS ----------------------
from robot_config import *
from robot_PID import *
from robot_util import *
from pybricks.tools import run_task, multitask, wait
# ------------------- MAIN PROGRAM -------------------

#
async def main():
    await multitask(drive_straight_pid(350, 400),
                    move_attachments_up())

    await drive_straight_pid(-15, 200)
    await left_attach_motor.run_angle(200, 100) #trash can
    await robot.turn(-10)
    await left_attach_motor.run_angle(400, 74)
    await robot.straight(-14)
    await left_attach_motor.run_angle(200, -20)
    await robot.turn(-3)
    await wait(1000)
    await robot.straight(30)
    await wait(250)
    await robot.straight(10)

    # Lifting solar panel
    await left_attach_motor.run_angle(10, -50)
    # await left_attach_motor.run_angle(300, -60)

    await run_attachment_until_stall(left_attach_motor, -200)
    await robot.straight(-90)
    # await left_attach_motor.run_angle(300, -90)
    await robot.turn(95)

    # To mushroom
    await robot.straight(580)
    await robot.turn(-5)
    await left_attach_motor.run_angle(300, 150)
    await robot.turn(24)
    await robot.straight(20)
    await left_attach_motor.run_angle(450, -140)
    await run_attachment_until_stall(left_attach_motor, -500)
    await robot.straight(20)
    await robot.turn(80)
    await run_attachment_until_stall(left_attach_motor, 500)
    await drive_straight_pid(110, 300)

    # Forest elder tree stick up
    await left_attach_motor.run_angle(500, -180)

    await robot.turn(-50) #Turning to drop seeds
    await robot.straight(100)
    await right_attach_motor.run_angle(250, -180)
    await robot.straight(-200)


run_task(main())