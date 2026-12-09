
import pygame

class WinWindow :
    
    
    def __init__(self , screen : pygame.Surface , size):
        
        self.screen = screen
        self.size = size
        
        

        
        
    def draw(self , score) :
        
        self.screen.fill((28, 28, 36))
        
        # width and heigt of the screen
        width , height = self.size
        
        # list of messages :
        messages = [
            ("YOU WIN!" , 100 , "yellow"), 
            (f"Final Score: {score}" , 60 , "white"),
            ("Congratulations!" , 50 , "white" ),
            ("You conquered all the mazes!" , 50 , "white"),
            ("Enter your name to save your score:" , 50 , "white"),
            ("PLAYER NAME" , 50 , "white" ),
            ("Press ENTER to save" , 60 , "yellow")
        ]
        
        start_y = height * 0.2
        spacing_y = height * 0.07
        
        
        for idx , label in enumerate(messages) :
            
            font = pygame.font.Font(None , label[1])
            text_surface = font.render(label[0] , True , label[2])
            
            x = (width - text_surface.get_width()) // 2 
            y = start_y + idx * spacing_y 
            
            self.screen.blit(text_surface , (x , y) )