from robot_config import *
from pybricks.tools import wait

async def drive_straight_pid(distance, speed=200):
    """Drive a signed distance in mm while correcting gyro heading."""
    if distance == 0:
        return

    kp = 5.0
    ki = 0.2
    kd = 1.0
    dt = 0.01

    robot.stop()
    robot.reset()
    hub.imu.reset_heading(0)

    integral = 0
    last_error = 0
    direction = 1 if distance > 0 else -1
    target = abs(distance)

    try:
        while abs(robot.distance()) < target:
            heading = hub.imu.heading()
            error = -heading

            integral += error * dt
            derivative = (error - last_error) / dt

            correction = kp * error + ki * integral + kd * derivative
            correction = max(-100, min(100, correction))

            robot.drive(direction * abs(speed), correction)

            last_error = error

            # Allow other tasks to run
            await wait(10)

    finally:
        robot.stop()