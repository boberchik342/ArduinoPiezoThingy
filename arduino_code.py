

class ArduinoCode:
    def __init__(self):
        self.last_time = 0
        self.setup_code = ""
        self.loopCode = ""
        self.command = 0

    def add_loop_code(self, code):
        if self.command % 8 == 0:
            c = f"\n\t{code}"
        else:
            c = f" {code}"
        print(c, end="")
        self.loopCode += c
        self.command += 1

    def add_setup_code(self, code):
        print(f"\t{code}")
        self.loopCode += "\t" + code + "\n"

    def wait_until(self, time):
        time = int(time)
        if time <= self.last_time: return
        self.add_loop_code(f"continuePlaying({time - self.last_time});")
        self.last_time = time