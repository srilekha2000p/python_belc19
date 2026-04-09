from abc import ABC, abstractmethod

class Engine(ABC):
    @abstractmethod
    def move_forward(self):
        pass
    @abstractmethod
    def stop(self):
        pass

class ElectricEngine(Engine):
    def move_forward(self):
        print("Electric Engine moving forward")
    def stop(self):
        print("Electric Engine stopped")

class PetrolEngine(Engine):
    def move_forward(self):
        print("Petrol Engine moving forward")
    def stop(self):
        print("Petrol Engine stopped")

class DieselEngine(Engine):
    def move_forward(self):
        print("Diesel Engine moving forward")
    def stop(self):
        print("Diesel Engine stopped")

# class EngineState:
#     def move_forward(self, engine: Engine):
#         engine.move_forward()
#     def stop(self, engine:Engine):
#         engine.stop()

# engine_state=EngineState()

# engine_state.move_forward(ElectricEngine())
# engine_state.stop(ElectricEngine())
# engine_state.move_forward(PetrolEngine())
# engine_state.stop(PetrolEngine())
# engine_state.move_forward(DieselEngine())
# engine_state.stop(DieselEngine())

class Car:
    def __init__(self, engine: Engine):
        self.engine = engine
    
    def accelerate(self):
        self.engine.move_forward()

    def apply_break(self):
        self.engine.stop()

car = Car(ElectricEngine())
car.accelerate()
car.apply_break()

car = Car(PetrolEngine())
car.accelerate()
car.apply_break()

car = Car(DieselEngine())
car.accelerate()
car.apply_break()