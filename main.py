# 4
class Phone:
    def __init__(self, model, battary, imei):
        self.model = model
        self._battary = battary
        self.__imei = imei

    def call(self, minutes):
        self._battary -= minutes

    def charge(self, x):
        self.__imei += x

    def info(self):
        print(f"model: {self.model}, battary: {self._battary}, inei: {self.__imei}")


p1 = Phone("17 PRO MAX", 90, 100)
p1.call(10)
p1.call(20)

p1.info()
