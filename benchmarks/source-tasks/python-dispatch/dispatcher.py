"""Intentionally faulty, original synthetic fixture. Not production code."""
class Dispatcher:
    def __init__(self, post, refresh):
        self.post, self.refresh = post, refresh
        self.running = False
        self.generation = 0
        self.pending = None
        self.next_due = 0

    def start(self, now_ns, hz):
        self.running = True
        self.generation += 1
        self.period = 1000 // hz
        self.next_due = now_ns + self.period

    def tick(self, now_ns):
        if not self.running or now_ns < self.next_due:
            return
        self.next_due = now_ns + self.period
        self.pending = self.generation

    def deliver(self, token):
        self.refresh()

    def stop(self):
        self.running = False
