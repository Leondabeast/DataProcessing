
import matplotlib.pyplot as plt
import math
import random
import time

class Rabbit():
    def __init__(self, pos_x, pos_y, angle, speed = 0.01, color = 'blue'):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.angle = angle
        self.speed = speed
        self.color = color

    def step(self):
        x = random.randint(0, 100)
        if x <= 20:
            self.angle += random.uniform(-math.pi/2, math.pi/2)


        if self.pos_x + self.speed * math.cos(self.angle) > 1:
            self.angle = math.pi + self.angle
        elif self.pos_x + self.speed * math.cos(self.angle) < 0:
            self.angle = math.pi + self.angle
        elif self.pos_y + self.speed * math.sin(self.angle) > 1:
            self.angle = math.pi + self.angle
        elif self.pos_y + self.speed * math.sin(self.angle) < 0:
            self.angle = math.pi + self.angle
        else:
            self.pos_y += self.speed * math.sin(self.angle)
            self.pos_x += self.speed * math.cos(self.angle)

class Experiment():
    def __init__(self, iterations, number_of_rabbits):
        self.iterations = iterations
        self.number_of_rabbits = number_of_rabbits
        self.Rabbits = []
        self.add_rabbits(self.number_of_rabbits)

    def add_rabbits(self, number_of_rabbits):
        for i in range(number_of_rabbits):
            self.Rabbits.append(Rabbit(random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, math.pi)))
            print(self.Rabbits[i].pos_x, self.Rabbits[i].pos_y, self.Rabbits[i].angle)
    def run(self, iterations=None):
        if iterations == None:
            iterations = self.iterations
        self.setup_plot()
        for i in range(iterations):
            
            
            
            self.step()
            
            self.draw()
            


    def step(self):
        for rabbit in self.Rabbits:
            
            rabbit.step()

    def draw(self):
        for rabbit in self.Rabbits:
            
            self.ax1.axis([0, 1, 0, 1])

            self.ax1.scatter(rabbit.pos_x, rabbit.pos_y, color=rabbit.color)

        plt.draw()
        plt.pause(0.01)
        self.ax1.cla()

    def setup_plot(self):
        self.fig, self.ax1 = plt.subplots(1)
        self.ax1.set_aspect('equal')
        self.ax1.axes.get_xaxis().set_visible(False)
        self.ax1.axes.get_yaxis().set_visible(False)

if __name__ == "__main__":
    
    my_experiment = Experiment(200, 2)
    my_experiment.run()
