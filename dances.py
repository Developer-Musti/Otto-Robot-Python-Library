class Dances:
    def __init__(self, conn):
        self.conn = conn

    def basic(self): self.conn.send("D")
    def selam(self): self.conn.send("W")
    def shake(self): self.conn.send("X")
