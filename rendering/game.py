from .maze import Maze
from .maze_loader import MazeLoader
from .hud import HUD
from level.level import Level
from Menu.States import GameState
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
        self.game_state.start_timer()
    
    
    def advance_level(self):
        
        if self.current_level.current_level >= len(self.config["level"]):
            print("Win")
            return
        
        level_index = self.game_state.level + 1
        self.build_level(level_index)
        
    
    def draw(self):
        
        self.maze.draw_maze()
        self.current_level.player.draw_player(self.maze , self.screen)
        # self.current_level.ghost.draw(self.maze , self.screen)
        for ghost in self.current_level.ghosts :
            ghost.draw(self.maze , self.screen)
        
        self.hud.draw(
            self.screen ,
            self.game_state.score,
            self.game_state.level,
            self.game_state.lives,
            self.game_state.remaining_time
        )
    
    
    def handle_event(self , event):
        
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP :
            pos_y , pos_x = self.current_level.player.current_pos
            
            self.current_level.player.image = self.current_level.player.up_pacman[0]            
            self.current_level.player.current_pos = (pos_y - 1 , pos_x )
            
        
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN :
                    pos_y , pos_x = self.current_level.player.current_pos
                    
                    self.current_level.player.image = self.current_level.player.down_pacman[0]
                    self.current_level.player.current_pos = (pos_y + 1 , pos_x )
        
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT :
                    pos_y , pos_x = self.current_level.player.current_pos
                    
                    self.current_level.player.image = self.current_level.player.right_pacman[0]
                    self.current_level.player.current_pos = (pos_y  , pos_x + 1 )
        
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT :
                    pos_y , pos_x = self.current_level.player.current_pos
                    
                    self.current_level.player.image = self.current_level.player.left_pacman[0]
                    self.current_level.player.current_pos = (pos_y  , pos_x - 1)