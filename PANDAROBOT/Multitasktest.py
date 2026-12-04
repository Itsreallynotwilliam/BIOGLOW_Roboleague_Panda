from robot_config import *
from robot_PID import *
from pybricks.tools import multitask, run_task

async def run_attachment_until_stall(motor,speed):
    motor.run(speed)
    while not motor.stalled():
        wait(10)
    motor.stop()



# Runs the provided coroutines
# Needs to defined as an async function to be passed as argument for run_task()
async def mtk(task1, task2):
    await multitask(task1(), task2())

async def move_attachment():
    await right_attach_motor.run_angle(500, -500)
    await right_attach_motor.run_angle(500, 500)

async def go_straight():
    await robot.straight(500)

run_task(mtk(go_straight, move_attachment))

# ----------------------- EXAMPLE -----------------------

