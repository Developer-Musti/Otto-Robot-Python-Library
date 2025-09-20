class Sensors:
    def __init__(self, conn):
        self.conn = conn

    def mesafe(self):
        self.conn.send("U")
        data = self.conn.read()
        try: return int(data)
        except: return None
