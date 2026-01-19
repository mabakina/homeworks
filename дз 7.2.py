#робот
class Laser():
    def does(self):
        return 'disintegrate'
class Claw():
    def does(self):
        return 'crush'
class SmartPhone():
    def does(self):
        return 'ring'
class Robot:
    def __init__(self):
        self.laser = Laser()
        self.claw = Claw()
        self.sp = SmartPhone()
    def does(self):
        print('робот может делать много дел одновременно:', self.laser.does(), self.claw.does(), self.sp.does())
a=Robot()
a.does()
