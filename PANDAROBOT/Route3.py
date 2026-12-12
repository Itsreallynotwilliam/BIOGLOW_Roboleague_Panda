from robot_config import *
from robot_PID import *
from robot_util import *

# ------------------- MAIN PROGRAM -------------------

async def main():
    # Flip up vine
    await multitask(drive_straight_pid(400, 500),
                    move_attachments_up())

    await robot.turn(40)
    await drive_straight_pid(290, 200)
    await robot.turn(50)
    await right_attach_motor.run_angle(400, -160)
    await drive_straight_pid(150, 250)
    await robot.turn(-95)
    await robot.straight(100)
    await right_attach_motor.run_angle(400, 90) #lift vine

    #Go to katydid (Missing!!!!)
    await robot.straight(-100)
    await robot.turn(95)
    await drive_straight_pid(-150, 250)
    await robot.turn(-50)
    await drive_straight_pid(-290, 200)
    await robot.turn(-40)
    await drive_straight_pid(-400, 500)

    # Katydid leaf
    await left_attach_motor.run_angle(400, -3000)  # Still in testing
    await left_attach_motor.run_angle(400, 100)

    await left_attach_motor.run_angle(400, 1000)
    await drive_straight_pid(-150, 200)
    # await robot.straight(-150)

    await robot.turn(30)
    await drive_straight_pid(-600, 900)
    # await robot.straight(-400)


run_task(main())