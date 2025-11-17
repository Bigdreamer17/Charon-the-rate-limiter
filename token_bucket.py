import time


class charon:
    def __init__(self, capacity, fillrate):
        self.capacity = capacity
        self.fillrate = fillrate  # Per second
        self.last_refilled = time.monotonic()
        self.tokens = capacity

    def refill(self):
        now = time.monotonic()  # current time not affected by system clock
        time_elapsed = now - self.last_refilled

        token_to_be_added = time_elapsed * self.fillrate

        if token_to_be_added > 0:
            self.tokens = min(self.capacity, self.tokens + token_to_be_added)
            self.last_refilled = now

    def checktoken(self, token=1):
        self.refill()
        if self.tokens >= token:
            self.tokens -= 1
            return True
        return False
