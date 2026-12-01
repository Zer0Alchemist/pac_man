import pygame


class HUD :
    
    
    
    def __init__(self):
        
        self.font = pygame.font.Font(None,40)
    
    
    def draw(self , 
             screen : pygame.Surface ,
             current_score ,
             current_level ,
             remaining_lives ,
             remaining_time):
        
        width = screen.get_width()
        height = screen.get_height()
        
        x = 40
        y = 30
        text_spacing = width * 0.28 
        
        lives_surface = self.font.render(f"lives : {remaining_lives}" , True , "white")
        
        
        screen.blit(lives_surface , (x , y))

        x = x + text_spacing
        
        
        score_surface = self.font.render(f"Score : {current_score}" , True , "white")


        screen.blit(score_surface , (x , y))
        
        x = x + text_spacing
                
        
        time_surface = self.font.render(f"time : {remaining_time}" , True , "white")
        
        
        screen.blit(time_surface , (x , y))

        x = x + text_spacing
        
        
        level_surface = self.font.render(f"current level : {current_level}" , True , "white")
        
             
        screen.blit(level_surface , (x , y))
    