class Movement:
    def __init__(self, conn):
        self.conn = conn

    def ileri(self): self.conn.send("F")
    def geri(self): self.conn.send("B")
    def sola(self): self.conn.send("L")
    def saga(self): self.conn.send("R")
