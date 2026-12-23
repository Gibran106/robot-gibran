class PID:
    def __init__(self, kp, ki=0.0, kd=0.0, output_limit=None):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.output_limit = output_limit
        self.integral = 0.0
        self.prev_error = None

    def compute(self, setpoint, measurement, dt):
        error = setpoint - measurement
        self.integral += error * dt
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / dt
        self.prev_error = error
        output = (self.kp * error + self.ki * self.integral
                  + self.kd * derivative)
        if self.output_limit is not None:
            output = max(-self.output_limit, min(self.output_limit, output))
        return output
