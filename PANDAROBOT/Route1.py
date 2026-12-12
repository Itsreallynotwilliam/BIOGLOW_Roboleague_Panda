from robot_config import *
from robot_PID import *
from robot_util import *





# Flipping the flag
async def main():
    await multitask(drive_straight_pid(480, 200),
                    move_left_up())
    await run_attachment_until_stall(left_attach_motor,200)
    await drive_straight_pid(-200,900)
    await left_attach_motor.run_angle(150,-135)
    # await(2000)
    await drive_straight_pid(150,900)
    await left_attach_motor.run_angle(150,135)
    await drive_straight_pid(-500,900)

run_task(main())