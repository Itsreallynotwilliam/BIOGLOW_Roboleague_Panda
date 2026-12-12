from robot_config import *
from pybricks.tools import wait, StopWatch


async def drive_straight_pid(distance, speed=200):
    if distance == 0:
        return

    kp = 5.0
    ki = 0.2
    kd = 1.0
    dt = 0.01

    robot.reset()
    hub.imu.reset_heading(0)

    integral = 0
    last_error = 0
    direction = 1 if distance > 0 else -1
    target = abs(distance)

    timer = StopWatch()
    timeout = 3000 + 2000 * target / max(abs(speed), 1)

    try:
        while True:
            traveled = direction * robot.distance()
            remaining = target - traveled

            # Stop when target is reached
            if remaining <= 0:
                break

            # Prevent infinite driving
            if timer.time() >= timeout:
                raise RuntimeError("PID drive timeout")

            heading = hub.imu.heading()
            error = -heading

            integral += error * dt
            derivative = (error - last_error) / dt

            correction = (
                kp * error
                + ki * integral
                + kd * derivative
            )

            correction = max(-100, min(100, correction))

            # Slow down when approaching target
            current_speed = min(
                abs(speed),
                max(50, remaining * 3)
            )

            robot.drive(
                direction * current_speed,
                correction
            )

            last_error = error
            # print(timer.time(), robot.distance(), remaining)
            await wait(10)

    finally:
        robot.brake()
        print("Final distance:", robot.distance())