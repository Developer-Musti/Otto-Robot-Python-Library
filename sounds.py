class Sounds:
    def __init__(self, conn):
        self.conn = conn

    def bip(self): self.conn.send("S")
    def melodi(self): self.conn.send("M")
    def uzun_bip(self): self.conn.send("Z")
