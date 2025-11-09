from circleshape import *
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x,y,radius)

	def draw(self,screen):
		pygame.draw.circle(screen,"white",self.position,self.radius,2)

	def update(self, dt):
		self.position += self.velocity*dt

	def split(self):
		self.kill()
		if self.radius == ASTEROID_MIN_RADIUS:
			return
		else:
			log_event("asteroid_split")
			random_angle = random.uniform(20,50)
			dir1 = self.velocity.rotate(random_angle)
			dir2 = self.velocity.rotate(-random_angle)
			new_radius = self.radius - ASTEROID_MIN_RADIUS
			Ast1 = Asteroid(self.position.x, self.position.y, new_radius)
			Ast2 = Asteroid(self.position.x,self.position.y,new_radius)
			Ast1.velocity = dir1*1.2
			Ast2.velocity = dir2*1.2


