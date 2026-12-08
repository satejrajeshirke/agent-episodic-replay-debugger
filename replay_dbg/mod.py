class ReplayDebugger:
    def __init__(self, trace): self.trace = trace; self.idx = 0
    def step(self):
        if self.idx >= len(self.trace): return None
        ev = self.trace[self.idx]; self.idx += 1; return ev
