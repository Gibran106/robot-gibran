from pid import PID

pid = PID(kp=2.0, ki=1.0, kd=0.05, output_limit=100)
speed = 0.0
dt = 0.1

for step in range(50):
    output = pid.compute(50.0, speed, dt)
    speed += (output - speed) * dt / 0.5
    print(f"t={step * dt:.1f}s speed={speed:.2f}")
