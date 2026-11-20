from robot_config import *
from robot_PID import *


async def main():
    await multitask(
        drive_straight_pid(100, 500),
        left_attach_motor.run_angle(150, -135, wait=False),
    )

    await robot.turn(90)
    await robot.straight(200)

run_task(main())