from robot_config import *
from robot_PID import *
from robot_util import *
from pybricks.tools import run_task, multitask

async def move_attachment():
    await run_attachment_until_stall(left_attach_motor, -200)
    # await run_attachment_until_stall(right_attach_motor, 200)

async def main():
    await whiteout(500)

    
run_task(main())