#!/usr/bin/env python3
#
#  Platformer.py
#  
#  Copyright 2025 Unknown <mohit@mohitarch>
#  
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#  
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#  
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#  
#  


import sys
import pygame

#making a class called game
class Game:                 

#init function for setting stuff about game	
	def __init__(self):
		pygame.init()   #Always need to initisalize
		pygame.display.set_caption('I\'m Baapi')    #Naming the window
		self.screen = pygame.display.set_mode((640,480))  # Resolution
		self.clock = pygame.time.Clock() #Getting clock function
		
		#uploading image into black screen, happens after Blank Screen>> comment
		self.img = pygame.image.load('data/images/clouds/cloud_1.png')
		#Setting an image colorkey
		self.img_pos = [160,260]
		self.movement = [False,False]


#For the game to run		
	def run(self):	
		while True:
			self.screen.fill((14,143,243)) #Base Colour of screen, will help fill PNG we added aboce too
			self.img_pos[1] += (self.movement[1] - self.movement[0])*2 #Positioning multiplied by movespeed
			self.screen.blit(self.img,self.img_pos)  #Positioning the self.img
			
			for event in pygame.event.get():      
				if event.type ==  pygame.QUIT:     #To Quit
					pygame.quit()
					sys.exit()
				if event.type == pygame.KEYDOWN:    #Pressing Keys
					if event.key == pygame.K_UP:
						self.movement[0] = True
					if event.key == pygame.K_DOWN:
						self.movement[1] = True
					
				if event.type == pygame.KEYUP:    #Pressing NOT pressing Keys
					if event.key == pygame.K_UP:
						self.movement[0] = False
					if event.key == pygame.K_DOWN:
						self.movement[1] = False
					
						
						
			pygame.display.update()   #Blank Screen
			self.clock.tick(60)	      #FPS

#run the game using run function of Game object
Game().run()
