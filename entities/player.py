import pygame
from rendering.maze import Maze

class Player :
    
    
    def __init__(self , seed , pos_player) :
        
        self.start_pos = pos_player
        self.current_pos = self.start_pos
        self.seed = seed
        self.pac_mans = {"stable" : "assets/pac_man.png",
                         "right" : ...
                         }
        self.right_pacman = ["assets/pac_man_assets/pac_man_right/pac_man_right_narrow.png"]
        self.left_pacman = ["assets/pac_man_assets/pac_man_left/pac_man_left_narrow.png"]
        self.up_pacman = ["assets/pac_man_assets/pac_man_up/pac_man_up_narrow.png"]
        self.down_pacman = ["assets/pac_man_assets/pac_man_down/pac_man_down_narrow.png"]
        self.circle_pacman = "assets/pac_man_assets/pac_man_circle/pac_man_circle.png"
        
        self.image = self.circle_pacman
        
        self.image_surface = None

        # I need here also other images of pacman of each direction

    def draw_player(self , maze : Maze , screen : pygame.Surface):
        maze_x = maze.maze_x
        maze_y = maze.maze_y
        cell_size = maze.cell_size
        
        player_y , player_x = self.current_pos
        
        center_x = maze_x + player_x * cell_size + (cell_size - 26 ) // 2
        center_y = maze_y + player_y * cell_size + (cell_size - 30 ) // 2
        
        self.image_surface = pygame.image.load(self.image)
        
        screen.blit(self.image_surface , (center_x , center_y ))
    
