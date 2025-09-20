class Arms:
    def __init__(self, conn):
        self.conn = conn

    def yukari(self): self.conn.send("A")   # Kollar yukarı
    def asagi(self): self.conn.send("a")   # Kollar aşağı
    def sallama(self): self.conn.send("K") # Selamlama hareketi
