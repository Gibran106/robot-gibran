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
        derivative = 0.0
        if self.prev_error is not None:
            derivative = (error - self.prev_error) / dt
        self.prev_error = error

        new_integral = self.integral + error * dt
        output = (self.kp * error + self.ki * new_integral
                  + self.kd * derivative)

        if self.output_limit is not None and abs(output) > self.output_limit:
            # Anti-windup: integral ditahan saat output jenuh searah error
            if error * output < 0:
                self.integral = new_integral
            return max(-self.output_limit, min(self.output_limit, output))

        self.integral = new_integral
        return output
