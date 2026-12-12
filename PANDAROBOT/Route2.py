from robot_config import *
from robot_PID import *
from robot_util import *
from pybricks.tools import run_task, multitask, wait


# ------------------- MAIN PROGRAM -------------------

async def main():
    #adjust arm
    await run_attachment_until_stall(right_attach_motor,-400)
    await right_attach_motor.run_angle(200, 80)

    # Grabbing the seed
    await drive_straight_pid(50)
    await robot.turn(47.5)
    await drive_straight_pid(395, 400)
    await drive_straight_pid(-15, 25)
    await run_attachment_until_stall(right_attach_motor, 400)
    await robot.straight(-600)

    # await drive_straight_pid(-500, 600)

    print("Voltage (mV):", hub.battery.voltage())

    # -----------NO PID-----------------
    # await robot.straight(40)
    # await robot.turn(37)
    # await robot.straight(400)
    # await right_attach_motor.run_angle(150, 55)
    # await robot.straight(-1000)


run_task(main())