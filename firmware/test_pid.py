from pid import PID


def test_proportional():
    pid = PID(kp=2.0)
    assert pid.compute(10, 4, 0.1) == 12.0


def test_anti_windup():
    pid = PID(kp=0.0, ki=1.0, output_limit=10)
    assert pid.compute(100, 0, 1.0) == 10
    assert pid.integral == 0.0
