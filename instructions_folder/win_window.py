
import pygame

class WinWindow :
    
    
    def __init__(self , screen : pygame.Surface , size):
        
        self.screen = screen
        self.size = size
        
        # list of messages :
        self.messages = [
            ("YOU WIN!" , 100 , "yellow"), 
            ("Final Score: 2500" , 60 , "white"),
            ("Congratulations!" , 50 , "white" ),
            ("You conquered all the mazes!" , 50 , "white"),
            ("Enter your name to save your score:" , 50 , "white"),
            ("PLAYER NAME" , 50 , "white" ),
            ("Press ENTER to save" , 60 , "yellow")
        ]
        

        
        
    def draw(self) :
        
        self.screen.fill((28, 28, 36))
        
        # width and heigt of the screen
        width , height = self.size
        
        
        start_y = height * 0.2
        spacing_y = height * 0.07
        
        
        for idx , label in enumerate(self.messages) :
            
            font = pygame.font.Font(None , label[1])
            text_surface = font.render(label[0] , True , label[2])
            
            x = (width - text_surface.get_width()) // 2 
            y = start_y + idx * spacing_y 
            
            self.screen.blit(text_surface , (x , y) )