import matplotlib.pyplot as plt
import math

class Rabbit():
    def __init__(self, pos_x, pos_y, angle, speed = 0.01, color = 'blue'):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.angle = angle
        self.speed = speed
        self.color = color

    def step(self):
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
    def __init__(self, iterations, rabbit):
        self.iterations = iterations
        self.rabbit = rabbit
        
        self.setup_plot()

    def run(self, iterations=None):
        if iterations == None:
            iterations = self.iterations

        for i in range(iterations):
            self.step()
            self.draw()

    def step(self):
        self.rabbit.step()

    def draw(self):
        self.ax1.axis([0, 1, 0, 1])

        self.ax1.scatter(self.rabbit.pos_x, self.rabbit.pos_y, color=self.rabbit.color)

        plt.draw()
        plt.pause(0.01)
        self.ax1.cla()

    def setup_plot(self):
        self.fig, self.ax1 = plt.subplots(1)
        self.ax1.set_aspect('equal')
        self.ax1.axes.get_xaxis().set_visible(False)
        self.ax1.axes.get_yaxis().set_visible(False)

if __name__ == "__main__":
    my_rabbit = Rabbit(0.25, 0.75, math.pi/4)
    my_experiment = Experiment(300, my_rabbit)
    my_experiment.run()
