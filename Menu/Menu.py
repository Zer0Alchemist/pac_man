

from pathlib import Path
from typing import Optional
import pygame
from .gfx import Bit_map_font
from .States import Screen_State




class MainMenu:

    BACKGROUND = (28, 28, 36) # blue clr
    YELLOW = (255, 210, 40) # yellow clr
    WHITE = (255, 255, 255) # white clr
    HELP_COLOR = (100, 55, 20) # help clr

    TITLE_PATH = (Path(__file__).parent / "assets" / "pac_man_title"
                      / "pac_man_title_transparent.png")

    
    

    
    OPTIONS = [
            ("Start Game", Screen_State.PLAYING),
            ("View Highscores", Screen_State.HIGHSCORES),
            ("Instructions", Screen_State.INSTRUCTIONS),
            ("Exit", Screen_State.EXIT),
        ]

    labels = [
        "START GAME",
        "VIEW HIGHSCORES",
        "INSTRUCTIONS",
        "EXIT"
        ]

    help = "UP / DOWN: SELECT     ENTER: CONFIRM"

    TITLE_PATH = (
    Path(__file__).parent.parent
    / "assets"
    / "pac_man_title"
    / "pac_man_title_transparent.png"
)

    def __init__(self , size):
        self.width , self.height = size
        self.selected = 0
        self.title = pygame.image.load(self.TITLE_PATH)
        self.image_width = self.title.get_width()
        self.image_height = self.title.get_height()
        self.x_image , self.y_image = (self.width - self.image_width) // 2 ,  self.height * 0.03

        


    def draw_image(self , screen : pygame.Surface) :
        screen.blit(self.title , (self.x_image , self.y_image))
        


    def handle_event(self , event) ->Optional[Screen_State]:
        if event.type != pygame.KEYDOWN :
            return None
        
        if event.key == pygame.K_UP :
            self.selected = (self.selected - 1) % len(self.OPTIONS)
        elif event.key == pygame.K_DOWN :
            self.selected = (self.selected + 1) % len(self.OPTIONS)
        elif event.key == pygame.K_RETURN :
            return self.OPTIONS[self.selected][1]
        elif event.key == pygame.K_ESCAPE:
            return Screen_State.EXIT
        return None

    def draw(self , screen : pygame.Surface):
        font = Bit_map_font(screen , (self.width , self.height))
        spacing_text = self.height * 0.09
        start_y_text = self.height * 0.34
        last_y = 0
        screen.fill(self.BACKGROUND)
        self.draw_image(screen)
        for index , label in enumerate(self.labels):
            y = int(start_y_text + index * spacing_text)
            last_y = y
            color = "white"
            if index == self.selected :
                color = "yellow"
                label = f">  {label}  <"
    
            font.draw_centered_text(label , y , color , 5)
    
        font.draw_centered_text(self.help , int(last_y + spacing_text * 2)  , "gray" , 2)
