
import pygame

from Menu.States import Screen_State

class LoseWindow :
    
    
    def __init__(self , screen : pygame.Surface , size):
        
        self.screen = screen
        self.size = size

        # player attributs
        self.player_name = ""
        self.max_lenght = 10
        
        

    def handle_event(self , event ) :

        if event.type != pygame.KEYDOWN :
            return None

        if event.key == pygame.K_RETURN :
            return Screen_State.MENU

        elif event.key == pygame.K_BACKSPACE :
            self.player_name = self.player_name[:-1]
        
        elif len(self.player_name) < 10 :

            char : str = event.unicode 

            if char.isalnum or char == " " :
                self.player_name += char
        
        return None
        
    def draw(self , score) :
        
        self.screen.fill((28, 28, 36))
        
        # width and heigt of the screen
        width , height = self.size
        
        # list of messages :
        messages = [
            ("GAME OVER" , 100 , "red"), 
            (f"Final Score: {score}" , 60 , "white"),
            ("Better luck next time!" , 50 , "white" ),
            ("Enter your name to save your score:" , 50 , "white"),
            ("PLAYER NAME" , 50 , "white" ),
            ("Press ENTER to save" , 60 , "yellow")
        ]
        
        start_y = height * 0.2
        spacing_y = height * 0.07
        
        
        for idx , label in enumerate(messages) :
            
            font = pygame.font.Font(None , label[1])
            text_surface = font.render(label[0] , True , label[2])

            if idx == 4 :
                text_surface = font.render(self.player_name , True , label[2])
            
            x = (width - text_surface.get_width()) // 2 
            y = start_y + idx * spacing_y 
            
            self.screen.blit(text_surface , (x , y) )