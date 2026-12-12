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

    await whiteout(500)
    await multitask(drive_straight_pid(420, 200), move_attachment()) 

    # Add code to stall
    await robot.turn(-65)

    await robot.turn(10)
    await drive_straight_pid(65,400)
    await robot.turn(-7)

    robot.settings(
        straight_speed=400,
        straight_acceleration=400,
        turn_acceleration=300,
        turn_rate=300,
    )

    await robot.turn(-30)
    await robot.straight(30)
    await robot.turn(-70)
    await robot.turn(60)

    await wait(1000)
    hub.light.on(Color.RED)

    await robot.straight(-180)  # Moving out from M1
    await robot.turn(-90)
    await robot.straight(-167)

    # await robot.straight(30)
    # await robot.turn(-5)
    # await robot.straight(5)
    # await robot.turn(-30)

    # await robot.straight(20)
    # await robot.turn(30)

    # await robot.turn(-50)
    # await robot.straight(200)
    # await robot.turn(7)
    # await robot.straight(150)


    # The buckwheat and going to R base

    await robot.straight(300)
    await robot.turn(40)

    # await robot.turn(20)
    # await robot.turn(-90)
    # await robot.straight(10)
    # await robot.straight(90)

    await robot.straight(150)
    await left_attach_motor.run_angle(140, 140)
    await robot.straight(-60)
    await left_attach_motor.run_angle(150, -150)
    await robot.straight(-10)
    await left_attach_motor.run_angle(150, -17)

    # Finishes mission 13 (arm comes back up)

    await robot.turn(50)
    await robot.straight(180)

    # await robot.turn(15)  # Just changed from 25

    await robot.turn(-20)
    await robot.straight(50)
    await left_attach_motor.run_angle(150, 167)

    # await robot.straight(110)

    await robot.turn(8)
    await robot.straight(110)  # Changed from 120
    await left_attach_motor.run_angle(50, -100)  # Does seed
    await robot.turn(-67)
    await robot.straight(400)

    await robot.turn(15)

    robot.settings(
        straight_speed=200,
        straight_acceleration=200,
        turn_acceleration=200,
        turn_rate=300,
    )

    await robot.straight(300)

    # await whiteout(200)

    robot.settings(
        straight_speed=400,
        straight_acceleration=400,
        turn_acceleration=200,
        turn_rate=300,
    )

    await robot.straight(-67)
    await robot.turn(50)
    await right_attach_motor.run_angle(150, -100)
    await robot.turn(45)
    await robot.straight(-67)
    await right_attach_motor.run_angle(150, -40)
    await robot.straight(150)
    await robot.straight(-167)
    await right_attach_motor.run_angle(150, 100)

    # await robot.turn(-45)
    # await robot.straight(200)

    await robot.turn(-40)
    await robot.straight(500)
    await robot.turn(20)
    await robot.straight(670)

    # hello


run_task(main())