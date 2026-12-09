import sys
import os
import time

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame

from Menu.States import Screen_State
from Menu.Menu import MainMenu
from Menu.Pause_Menu import PauseMenu

from parsing.parsing import Parsing , config_Error
from instructions_folder.instructions import Instructions
from instructions_folder.win_window import WinWindow
from instructions_folder.lose_window import LoseWindow

from rendering.game import Game


class State :

    state = Screen_State.MENU

class App :

    def __init__(self , config):

        self.size = (1920 , 1080)
        self.config = None       
        pygame.init()
        self.clock = pygame.time.Clock()
                        
        self.screen = pygame.display.set_mode((self.size))
        pygame.display.set_caption("pac_man_sboo3a")

        self.state : State = State()
        
        self.pac_man_menu = MainMenu(self.size)
        
        self.pac_man_instructions = Instructions(self.size)
        
        self.game_play = Game(self.size , self.screen , config)
        self.pause_menu = PauseMenu(self.screen , self.size)
        self.win_window = WinWindow(self.screen , self.size)
        self.lose_window = LoseWindow(self.screen , self.size)


    








    def game_loop(self):
        
        
        running = True
        dt = 0
        while running :            

            if self.state.state == Screen_State.MENU :
                self.pac_man_menu.draw(self.screen)

            if self.state.state == Screen_State.PLAYING :
                self.screen.fill((28, 28, 36))
                self.game_play.game_state.update_timer()
                
                dt = self.clock.tick(60)
                # dt is the delay time since the previous game loop frame in milis
                
                new_state = self.game_play.update(dt)
                if new_state is not None :
                    self.state.state = new_state

                self.game_play.draw()
            
            if self.state.state == Screen_State.PAUSE_MENU :
                self.screen.fill(((28, 28, 36)))
                self.pause_menu.draw()
            
            if self.state.state == Screen_State.WIN_WINDOW :
                self.win_window.draw(self.game_play.game_state.score)
            
            if self.state.state == Screen_State.LOSE_WINDOW :
                self.lose_window.draw(self.game_play.game_state.score)

            if self.state.state == Screen_State.EXIT :
                running = False

            if self.state.state == Screen_State.INSTRUCTIONS :
                self.screen.fill("black")
                self.pac_man_instructions.draw(self.screen)
        
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                
                if self.state.state == Screen_State.MENU :
                    new_state = self.pac_man_menu.handle_event(event)
                    if new_state is not None :
                        self.state.state = new_state

                    if new_state == Screen_State.HIGHSCORES :
                        self.state.state = Screen_State.MENU
                        print(f"{new_state} screen not implemented yet")
                    if new_state == Screen_State.PLAYING :
                        self.game_play.game_state.start_timer()

                if self.state.state == Screen_State.PLAYING :
                    new_state = self.game_play.handle_event(event)
                    if new_state is not None :
                        self.state.state = new_state
                
                if self.state.state == Screen_State.PAUSE_MENU :
                    new_state = self.pause_menu.handle_event(event)
                    if new_state is not None :
                        self.state.state = new_state
                    if new_state == Screen_State.PLAYING :
                        self.game_play.game_state.resume_timer()

                if self.state.state == Screen_State.LOSE_WINDOW :
                    new_state = self.lose_window.handle_event(event)

                    if new_state is not None :
                        self.state.state = new_state

                if self.state.state == Screen_State.WIN_WINDOW : 
                    new_state = self.win_window.handle_event(event)

                    if new_state is not None :
                        self.state.state = new_state
                
                if event.type == pygame.KEYDOWN and event.key == pygame.K_p and self.state.state not in (Screen_State.LOSE_WINDOW , Screen_State.WIN_WINDOW):
                    self.state.state = Screen_State.PAUSE_MENU
                    self.game_play.game_state.pause_timer()
                    
                   
                if event.type == pygame.KEYDOWN and  event.key == pygame.K_ESCAPE and not self.state.state == Screen_State.PAUSE_MENU :
                    self.state.state = Screen_State.MENU
                    
                if event.type == pygame.KEYDOWN and event.key == pygame.K_q and self.state.state not in (Screen_State.LOSE_WINDOW , Screen_State.WIN_WINDOW):
                    running = False    

            pygame.display.update()

            # print(dt)
            



        pygame.quit()





def main():

    # I should parse the config here and pass it to the app object
    
    parsing = Parsing("config_folder/config.json")
    # parsing = Parsing("tt.txt")
    
    a = None
    try :
        
        a = parsing.parse_config()
    
    except config_Error as e :
        print(e)
    
    
    if a :
        print(a)
    
    # exit(0)
    pac_man_app = App(config=a)
    


    pac_man_app.game_loop()

if __name__ == "__main__" :
    main()