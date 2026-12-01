

import pygame


class Instructions :

    

    def __init__(self , size):
        pygame.init()
        self.size = size
        self.width , self.height = size
        self.instructions = pygame.image.load("assets/pac_man_instructions.png").convert()
        
        self.image_width = self.instructions.get_width()
        self.image_height = self.instructions.get_height()
        
        self.x_center = (self.width - self.image_width) // 2
        self.y_center = (self.height - self.image_height) // 2


    def draw(self , screen : pygame.Surface):
        screen.blit(self.instructions , (self.x_center , self.y_center))
    