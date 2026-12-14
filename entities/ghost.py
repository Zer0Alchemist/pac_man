
import pygame
from rendering.maze import Maze
class Ghost :
    
    def __init__(self , name , start_position , ghost_path):
        self.name = name
        # Blinky - Red
        # Pinky - Pink
        # Inky - Cyan(light blue)
        # Clyde - Orange
        
        self.start_position = start_position
        # self.current_position = start_position this is needed after
        self.image = pygame.image.load(ghost_path)
    
    def draw(self , maze : Maze , screen : pygame.Surface):
        
        maze_x = maze.maze_x
        maze_y = maze.maze_y
        
        cell_size = maze.cell_size
        
        y , x = self.start_position
        
        center_x = maze_x + x * cell_size + ((cell_size - 35) // 2)
        center_y = maze_y + y * cell_size + ((cell_size - 30) // 2)
        
        screen.blit(self.image , (center_x , center_y))