from robot_config import *
from robot_PID import *
from robot_util import *
from pybricks.tools import run_task, multitask, wait


async def move_attachment():
    await run_attachment_until_stall(left_attach_motor, -200)
    await run_attachment_until_stall(right_attach_motor, 200)

# ------------------- MAIN PROGRAM -------------------

async def main():
    # Pushing the red thing to raise the drone
    await whiteout(300)
    await multitask(drive_straight_pid(425, 300), move_attachment()) 

    # Add code to stall
    await robot.turn(-65)

    await robot.turn(10)
    await drive_straight_pid(65,400)
    await robot.turn(-7)

    await robot.turn(-30)
    await drive_straight_pid(30,400)
    await robot.turn(-70)
    await robot.turn(60)

    await wait(1000)

    await robot.straight(-180)  # Moving out from M1
    await robot.turn(-90)
    await robot.straight(-167)

    # The buckwheat and going to R base

    await robot.straight(300)
    await robot.turn(45)
    hub.light.on(Color.ORANGE)

    await robot.straight(140) #to buckwheat
    await left_attach_motor.run_angle(240, 140)
    await robot.straight(-60)
    await left_attach_motor.run_angle(150, -150)
    await multitask(drive_straight_pid(-10,400),move_attachments_up())
    hub.light.on(Color.ORANGE)

    # # Finishes mission 13 (arm comes back up)

    await robot.turn(50)
    await drive_straight_pid(250,400)


    await robot.turn(-23)

    await drive_straight_pid(110,600)
    await robot.turn(-50)
    await drive_straight_pid(400,600)
    await robot.turn(25)
    await drive_straight_pid(240,300) #pushing in ant

    await drive_straight_pid(-100,500)
    await robot.turn(120)
    await drive_straight_pid(-200,500)
    await robot.turn(30)
    await drive_straight_pid(400,300) #pushing into mission
    homespeed = 1000

    await drive_straight_pid(-100,homespeed)
    await robot.turn(-45)
    await drive_straight_pid(300,homespeed)
    await robot.turn(45)
    await drive_straight_pid(1000,homespeed)


run_task(main())