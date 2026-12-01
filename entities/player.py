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
        # I need here also other images of pacman of each direction
        self.right_pacman = [ 0 , "assets/pac_man_assets/pac_man_right/pac_man_right_narrow.png" ,
                             "assets/pac_man_assets/pac_man_right/pac_man_right_wide.png"]
        self.left_pacman = [0 , "assets/pac_man_assets/pac_man_left/pac_man_left_narrow.png" , 
                            "assets/pac_man_assets/pac_man_left/pac_man_left_wide.png"]
        self.up_pacman = [ 0 , "assets/pac_man_assets/pac_man_up/pac_man_up_narrow.png",
                          "assets/pac_man_assets/pac_man_up/pac_man_up_wide.png"]
        self.down_pacman = [ 0 , "assets/pac_man_assets/pac_man_down/pac_man_down_narrow.png", 
                            "assets/pac_man_assets/pac_man_down/pac_man_down_wide.png"]

        
        self.circle_pacman = "assets/pac_man_assets/pac_man_circle/pac_man_circle.png"
        
        self.image = self.circle_pacman
        
        self.image_surface = None

        self.direction = None
        self.next_direction = None
        
        self.move_timer = 0
        self.delay_time = 150
        
        

    def draw_player(self , maze : Maze , screen : pygame.Surface):
        maze_x = maze.maze_x
        maze_y = maze.maze_y
        
        cell_size = maze.cell_size
        
        player_y , player_x = self.current_pos
        
        center_x = maze_x + player_x * cell_size + (cell_size - 26 ) // 2
        center_y = maze_y + player_y * cell_size + (cell_size - 30 ) // 2
        
        self.image_surface = pygame.image.load(self.image)
        
        screen.blit(self.image_surface , (center_x , center_y ))
    

    def move(self , direction : str , grid : list[list[int]]):
        
        # directions is a dictionary of (dy, dx , bit of the wall of the curremt cell , bit of the wall of the opposite cell)
        
        curr_pos_y , curr_pos_x = self.current_pos
        width = len(grid[0])
        height = len(grid)
        
        
        directions = {
            "up" : (-1 , 0 , 1 , 4),
            "down" : (1 , 0 , 4 , 1),
            "left" : (0 , -1 , 8 , 2),
            "right" : (0 , 1 , 2 , 8)
        }
        
        dy , dx , bit_wall , bit_opposite_cell = directions[direction]
        
        new_pos_y , new_pos_x = curr_pos_y + dy , curr_pos_x + dx
        
        # check here if out of maze borders
        if not ( 0 <= new_pos_x < width and 0 <= new_pos_y < height) :
            return
        
        current_cell = grid[curr_pos_y][curr_pos_x]
        next_cell = grid[new_pos_y][new_pos_x]
        
        # check if there is the wall in the current cell it should not be
        if  (current_cell & bit_wall ):
            return
        # check if there is the wall in the opposite cell it should not be also to pass
        if  (next_cell & bit_opposite_cell ):
            return
        
        self.current_pos = (new_pos_y , new_pos_x)
        if direction == "up":
            if self.up_pacman[0] == 0 :
                self.image = self.up_pacman[1]
                self.up_pacman[0] += 1
            else :
                self.image = self.up_pacman[2]
                self.up_pacman[0] -= 1
        
        elif direction == "down":
            if self.down_pacman[0] == 0 :
                self.image = self.down_pacman[1]
                self.down_pacman[0] += 1
            else :
                self.image = self.down_pacman[2]
                self.down_pacman[0] -= 1
            

        
        elif direction == "right" :
            if self.right_pacman[0] == 0 :
                self.image = self.right_pacman[1]
                self.right_pacman[0] += 1
            else :
                self.image = self.right_pacman[2]
                self.right_pacman[0] -= 1
            

        
        elif direction == "left":
            if self.left_pacman[0] == 0 :
                self.image = self.left_pacman[1]
                self.left_pacman[0] += 1
            else :
                self.image = self.left_pacman[2]
                self.left_pacman[0] -= 1
            
        
        
    
    def can_move(self , direction , grid ) -> bool:
        
        # directions is a dictionary of (dy, dx , bit of the wall of the curremt cell , bit of the wall of the opposite cell)
                
        curr_pos_y , curr_pos_x = self.current_pos
        width = len(grid[0])
        height = len(grid)
        
        
        directions = {
            "up" : (-1 , 0 , 1 , 4),
            "down" : (1 , 0 , 4 , 1),
            "left" : (0 , -1 , 8 , 2),
            "right" : (0 , 1 , 2 , 8)
        }
        
        dy , dx , bit_wall , bit_opposite_cell = directions[direction]
        
        new_pos_y , new_pos_x = curr_pos_y + dy , curr_pos_x + dx
        
        # check here if out of maze borders
        if not ( 0 <= new_pos_x < width and 0 <= new_pos_y < height) :
            return False
        
        current_cell = grid[curr_pos_y][curr_pos_x]
        next_cell = grid[new_pos_y][new_pos_x]
        
        # print("can_move")
        f = 0
        # check if there is the wall in the current cell it should not be
        if  (current_cell & bit_wall ):
            f = 1
        d = 0
        # check if there is the wall in the opposite cell it should not be also to pass
        if  (next_cell & bit_opposite_cell ):
            d = 1
        
        if ( f == 0 and d == 0) :
            return True
        else :
            return False
        
    
    def update(self , dt , grid):

        if self.next_direction is not None :

            if self.can_move(self.next_direction , grid)  :
                self.direction = self.next_direction
                
        if self.direction is None :

            return
        
 
        self.move_timer += dt
        
        
        if self.move_timer >= self.delay_time :
            self.move(self.direction , grid)
            self.move_timer = 0
        
        
        