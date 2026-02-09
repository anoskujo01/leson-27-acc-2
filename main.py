class vehicle:
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage
modelX=vehicle(2000,20030)
print("model max speed:",modelX.max_speed)
print("modle mileage:",modelX.mileage)