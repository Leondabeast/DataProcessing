
import matplotlib.pyplot as plt
import math
import random
import time


class Creature():
    def __init__(self, pos_x, pos_y, angle,  birthrate=0, reproduce=False, alive=True, speed=0.01, color='black'):
        self.pos_x = pos_x
        self.pos_y = pos_y
        self.angle = angle
        self.birthrate = birthrate
        self.reproduce = reproduce
        self.alive = alive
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

    def distance(self, other):
        
        return math.sqrt((self.pos_x - other.pos_x)**2 + (self.pos_y - other.pos_y)**2)

    def interact(self, other):
        if type(self) == type(other):
            r = random.randint(0, 100)
            if r < 100*self.birthrate:
                self.reproduce = True





class Rabbit(Creature):
    def __init__(self, pos_x, pos_y, angle, birthrate, sicktime=0, sick=False, maxsicktime=20, speed = 0.01, color = 'blue'):
        super().__init__(pos_x, pos_y, angle)
        self.birthrate = birthrate
        self.speed = speed
        self.color = color
        self.sicktime = sicktime
        self.sick = sick
        self.maxsicktime = maxsicktime

    def step(self):
        x = random.randint(0, 100)
        if x <= 20:
            self.angle += random.uniform(-math.pi/2, math.pi/2)

        super().step()

        x2 = random.randint(0, 100)
        if x <= 2:
            self.sick = True



class Fox(Creature):
    def __init__(self, pos_x, pos_y, angle, birthrate, hunger=0, speed = 0.03, color = 'red'):
        super().__init__(pos_x, pos_y, angle)
        self.birthrate = birthrate
        self.hunger = hunger
        self.speed = speed
        self.color = color
        


    def step(self):
        x = random.randint(0, 100)
        if x <= 20:
            self.angle += random.uniform(-math.pi/4, math.pi/4)
        self.hunger += 1
        if self.hunger > 80:
            self.alive = False

        print(self.hunger)
        

        super().step()

    def interact(self, other):
        super().interact(other)
        if type(other) == Rabbit:
            self.hunger = 0
            other.alive = False
            if other.sick == True:
                self.alive = False


class Experiment():
    def __init__(self, iterations, number_of_rabbits, number_of_foxes, birthrate_rabbits, birthrate_foxes, max_creatures=50, visualize=True, interaction_distance=0.05):
        self.iterations = iterations
        self.number_of_rabbits = number_of_rabbits
        self.number_of_foxes = number_of_foxes
        self.birthrate_rabbits = birthrate_rabbits
        self.birthrate_foxes = birthrate_foxes
        self.interaction_distance = interaction_distance
        self.max_creatures = max_creatures
        self.visualize = visualize
        
        self.creatures = []
        while len(self.creatures) < max_creatures and (number_of_foxes + number_of_rabbits) != len(self.creatures):
            self.add_rabbits(self.number_of_rabbits)
            self.add_foxes(self.number_of_foxes)

    def add_rabbits(self, number_of_rabbits):
        for i in range(number_of_rabbits):
            self.creatures.append(Rabbit(random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, math.pi), self.birthrate_rabbits))
            print(self.creatures[i].pos_x, self.creatures[i].pos_y, self.creatures[i].angle)


    def add_foxes(self, number_of_foxes):
        for i in range(number_of_foxes):
            self.creatures.append(Fox(random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, math.pi), self.birthrate_foxes))
            print(self.creatures[i].pos_x, self.creatures[i].pos_y, self.creatures[i].angle)

    
    def run(self, iterations=None):
        if iterations == None:
            iterations = self.iterations
        self.setup_plot()
        for i in range(iterations):
            
            
            
            self.step()
            self.resolve_deaths()
            self.sickcheck()
            self.handle_interaction()
            self.resolve_reproduction()
            if self.visualize:
                self.draw()

    def count_creatures(self):
        rabittss = []
        foxxess = []
        for i in range(len(self.creatures)):
            if type(self.creatures[i]) == Rabbit:
                rabittss.append(self.creatures[i])
            elif type(self.creatures[i]) == Fox:
                foxxess.append(self.creatures[i])
        return (rabittss, foxxess)

    def resolve_deaths(self):
        for creature in self.creatures:
            if creature.alive == False:
                self.creatures.remove(creature)
                
    
    def resolve_reproduction(self):
        for creature3 in self.creatures:
            if creature3.reproduce == True:
                self.creatures.append(type(creature3)(random.uniform(0, 1), random.uniform(0, 1), random.uniform(0, math.pi), self.birthrate_rabbits))
                creature3.reproduce = False
                

    def sickcheck(self):
        for creature6 in self.creatures:
            if type(creature6) == Rabbit:
                if creature6.sick == True:
                    creature6.color = 'green'
                    creature6.sicktime += 1
                    if creature6.sicktime == creature6.maxsicktime:
                        creature6.sick = False
                        creature6.color = 'blue'
                        creature6.sicktime = 0

    def handle_interaction(self):
        for creature1 in self.creatures:
            for creature2 in self.creatures:
                if creature1 is not creature2 and creature1.distance(creature2) < self.interaction_distance:
                    creature1.interact(creature2)
            


    def step(self):
        for rabbit in self.creatures:
            
            rabbit.step()

    def draw(self):
        for rabbit in self.creatures:
            
            self.ax1.axis([0, 1, 0, 1])

            self.ax1.scatter(rabbit.pos_x, rabbit.pos_y, color=rabbit.color)

        plt.draw()
        plt.pause(0.02)
        self.ax1.cla()

    def setup_plot(self):
        self.fig, self.ax1 = plt.subplots(1)
        self.ax1.set_aspect('equal')
        self.ax1.axes.get_xaxis().set_visible(False)
        self.ax1.axes.get_yaxis().set_visible(False)

if __name__ == "__main__":
    
    my_experiment = Experiment(200, 6, 1, 0.03, 0.1)
    my_experiment.run()
