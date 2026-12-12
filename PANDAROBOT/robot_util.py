from robot_config import *
from robot_PID import *
from pybricks.tools import wait, multitask, StopWatch


hub.light.on(Color.GREEN)

voltage_mv = hub.battery.voltage()
compvoltage = 8000

print("voltage: "+ str(voltage_mv))
if voltage_mv >= compvoltage:
    hub.light.on(Color.BLUE)
else: 
    hub.light.on(Color.RED)


# Runs attachment until it stalls
async def run_attachment_until_stall(motor, speed, timeout=1500):
    timer = StopWatch()
    motor.run(speed)

    try:
        while not motor.stalled():
            if timer.time() >= timeout:
                print("Attachment timeout")
                return False

            await wait(10)

        print("Stall detected")
        return True

    finally:
        motor.brake()


async def move_attachments_up():
    await multitask(
        run_attachment_until_stall(left_attach_motor, -200),
        run_attachment_until_stall(right_attach_motor, 200)
    )

async def move_left_up():
    await multitask(
        run_attachment_until_stall(left_attach_motor, -200),
    )

# Runs provided coroutines simultaneously
async def mtk(task1, task2):
    await multitask(task1(), task2())

# Whiteout
async def whiteout(speed):
    while (await color_sensor.color()) == Color.WHITE:
        robot.drive(speed, 0)
        await wait(10)

    robot.stop()