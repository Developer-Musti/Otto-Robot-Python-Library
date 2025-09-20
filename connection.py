import serial, time

class Connection:
    def __init__(self, port="COM3", baudrate=9600, timeout=1):
        self.ser = serial.Serial(port, baudrate, timeout=timeout)
        time.sleep(2)
        print("Otto bağlantısı kuruldu.")

    def send(self, command):
        self.ser.write(command.encode())

    def read(self):
        return self.ser.readline().decode().strip()

    def close(self):
        self.ser.close()
        print("Bağlantı kapandı.")
