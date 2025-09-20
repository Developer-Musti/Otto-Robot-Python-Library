from .core.connection import Connection
from .core.movement import Movement
from .core.arms import Arms
from .core.sounds import Sounds
from .core.sensors import Sensors
from .core.ledmatrix import LEDMatrix
from .core.dances import Dances

class Otto:
    def __init__(self, port="COM3", baudrate=9600):
        self.conn = Connection(port, baudrate)

        self.movement = Movement(self.conn)
        self.arms = Arms(self.conn)
        self.sounds = Sounds(self.conn)
        self.sensors = Sensors(self.conn)
        self.led = LEDMatrix(self.conn)
        self.dances = Dances(self.conn)

    def kapat(self):
        self.conn.close()