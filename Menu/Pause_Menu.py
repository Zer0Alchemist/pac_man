
import pygame

from .States import Screen_State




class PauseMenu :
    
    
    def __init__(self , screen : pygame.Surface , size ):
        
        self.screen = screen
        self.size = size
        
        self.title = "Pause Menu :"

        # just the labels
        self.labels = [
            "Resume",
            "Back to the Main Menu"
        ]
        
        
        # selected
        self.selected = 0

        # font
        self.font_title = pygame.font.Font(None , 100)
        self.font_options = pygame.font.Font(None , 70)
        
        
        
    def handle_event(self , event : pygame.event.Event ):
        
        if event.type != pygame.KEYDOWN :
            return None
        
        if event.key == pygame.K_DOWN :
            self.selected = (self.selected + 1 ) % len(self.labels)
        
        elif event.key == pygame.K_UP :
            self.selected = (self.selected - 1) % len(self.labels)
        
        elif event.key == pygame.K_ESCAPE :
            return Screen_State.MENU
        elif event.key == pygame.K_RETURN and self.selected == 0:
            return Screen_State.PLAYING
        elif event.key == pygame.K_RETURN and self.selected == 1:
                    return Screen_State.MENU
        return None 
                
    
    def draw(self) :
        
        screen_width , screen_height = self.size
        
        # drawing for the title
        
        title_surface = self.font_title.render(self.title , True , "white")
        
        start_y = screen_height * 0.3
        
        width_title = title_surface.get_width()
        self.screen.blit(title_surface , ((screen_width - width_title) // 2 , start_y))

        # drawing for the labels
        
        spacing_title = 0.1
        
        spacing_y = screen_width * 0.05
        
        start_y = start_y + screen_height * spacing_title
        
        for  label_index , label in enumerate(self.labels) :
            color = "white"
            

            if label_index == self.selected :
                color = "yellow"
            
            label_surface = self.font_options.render(label , True , color)
            
            x = (screen_width - label_surface.get_width() ) // 2
            y = start_y + ( label_index * spacing_y )
            
            self.screen.blit(label_surface , (x , y))
            
        
        