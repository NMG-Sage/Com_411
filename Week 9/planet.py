class Planet:
    humans = []
    robots = []
    name = ""

    def add_human(self, human_object=input("Enter a human object to add: ")):
        self.humans.append(human_object)

    def remove_human(self, human_object=input("Enter a human to remove: ")):
        self.humans.remove(human_object)

    def add_robot(self, robot_object=input("Enter a robot object to add: ")):
        self.robots.append(robot_object)

    def remove_robot(self, robot_object=input("Enter a robot object to remove: ")):
        self.robots.remove(robot_object)

    def __repr__(self):
        return f"Human objects: {self.humans}\n Robot objects: {self.robots}"

    def __str__(self):
        return f"The current human objects are {self.humans} and the robot objects {self.robots}"


if __name__ == "__main__":
    new_planet = Planet()
    
    print(str(new_planet))
