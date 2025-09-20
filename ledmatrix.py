class LEDMatrix:
    def __init__(self, conn):
        self.conn = conn

    def mutlu(self): self.conn.send("H")
    def uzgun(self): self.conn.send("h")
    def sasirmis(self): self.conn.send("O")
    def kalp(self): self.conn.send("C")
