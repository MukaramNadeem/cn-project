#ai generated code (google ai mode)
import threading
import time

class Countdown:
    def __init__(self, interval, function, args=None, kwargs=None):
        self.interval = interval
        self.timer = threading.Timer(interval, function, args, kwargs)
        self.end_time = None

    def start(self):
        self.end_time = time.monotonic() + self.interval
        self.timer.start()

    def cancel(self):
        self.timer.cancel()

    def remaining(self):
        if self.end_time is None or not self.timer.is_alive():
            return 0.0
        return max(0.0, self.end_time - time.monotonic())


# t = Countdown(5.0, lambda: print("Done!"))
# t.start()

# # time.sleep(2)
# print(f"Time left: {t.remaining():.2f} seconds")
