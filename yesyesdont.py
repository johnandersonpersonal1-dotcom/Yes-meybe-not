class Robot:
    # The __init__ method sets up the robot's attributes
    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    # A method to introduce the robot
    def introduce(self):
        print(f"Hello! I am {self.name}.")
        print(f"Model: {self.model}")
        print(f"My primary purpose is: {self.purpose}")

# Creating an 'instance' (object) of the Robot class
my_robot = Robot("Sparky", "v2.0", "Helping with daily tasks")

# Calling the method to introduce the robot
my_robot.introduce()
