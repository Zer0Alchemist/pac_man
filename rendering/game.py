from .maze import Maze
from .hud import HUD
from level.level import Level
from Menu.States import GameState , Screen_State
import pygame

class Game :
    
    
    
    def __init__(self , size , screen , config):
        
        self.size = size
        self.config = config
        self.screen = screen
        
        self.current_level = None
        self.maze = None
        
        
        self.hud = HUD()

        
        
        self.game_state = GameState(
                                    0,
                                    self.config["lives"],
                                    1,
                                    self.config["level_max_time"]
                                    )
        
        # chead mode attr
        self.cheat_mode = False
        self.invisible = False
        
        # this ^ will be checked in lose life method for dicreasing lifes
        
        self.build_level(1)
        
        
    def build_level(self , level_index ):
        
        level_config = self.config["level"][level_index - 1]
        
        self.current_level = Level(
            level_index,
            level_config,
            self.config
        )
        
        self.maze = Maze(
            self.size,
            self.screen,
            self.current_level.grid,
            self.current_level.pacgums,
            self.current_level.super_pacgums
        )

        self.game_state.level = level_index
    
    
    def advance_level(self):
        
        if self.current_level.current_level >= len(self.config["level"]):
            return Screen_State.WIN_WINDOW
        
        level_index = self.game_state.level + 1
        self.build_level(level_index)
        
        return None
        
    
    def draw(self):
        
        self.maze.draw_maze()
        self.current_level.player.draw_player(self.maze , self.screen)
        # for ghost in self.current_level.ghosts :
        #     ghost.draw(self.maze , self.screen)
        
        self.hud.draw(
            self.screen ,
            self.game_state.score,
            self.game_state.level,
            self.game_state.lives,
            self.game_state.remaining_time
        )
    
    
    def handle_event(self , event):
                
        directions = {
            pygame.K_UP : "up",
            pygame.K_DOWN : "down",
            pygame.K_RIGHT : "right",
            pygame.K_LEFT : "left"
        }
        
        
        if event.type == pygame.KEYDOWN :
            direction = directions.get(event.key)
            
            if direction is not None :
                self.current_level.player.next_direction = direction
            
            elif event.key == pygame.K_c :
                self.cheat_mode = True
            elif event.key == pygame.K_i and  self.cheat_mode == True :
                self.invisible = not self.invisible
            elif event.key == pygame.K_n and self.cheat_mode == True :
                return self.advance_level()
            
            return None

    # def lose_life 
    # def win life
    
    def update(self , dt):
        # check if there is lives or not
        if self.game_state.lives <= 0 :
            return Screen_State.LOSE_WINDOW
        
        # check if there is time or not
        if self.game_state.remaining_time <= 0 :
            return Screen_State.LOSE_WINDOW
         
        self.current_level.player.update(dt , self.current_level.grid)
        
        return None