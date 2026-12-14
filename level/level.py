from rendering.maze_loader import MazeLoader
from entities.player import Player
from entities.ghost import Ghost
import random

    

class Level :
    
    def __init__(self , current_level , level_config , config ):
        self.current_level = current_level
        self.seed = config["seed"] + current_level - 1
        
        self.grid = MazeLoader(level_config["width"],
                               level_config["height"], 
                               seed = self.seed
                               ).generate_maze()
        # self.grid[0][0] += 4
        # self.grid[1][0]+=1
        # print(self.grid[0][0] & 1)
        # print(self.grid[1][0] & 1)
        
        self.num_pacgums = config["pacgum"]
        # print(self.num_pacgums)
        self.validate_pacgums()
        
        self.pacgums : list[tuple[int , int]] = self.generate_pacgums()
        self.super_pacgums : list[tuple[int , int]] = self.generate_super_pacgums()

        
        self.max_time = config["level_max_time"]
        
        self.player = Player(self.seed , self.get_pos_player())
        self.ghosts = [
            Ghost("Blinky" , self.get_ghost_position("Blinky") , "assets/blinky.png"),
            Ghost("Pinky" , self.get_ghost_position("Pinky") , "assets/pinky.png"),
            Ghost("Inky" , self.get_ghost_position("Inky") , "assets/inky.png" ),
            Ghost("Clyde" , self.get_ghost_position("Clyde") , "assets/clyde.png" )
        
        ]
        self.rng = random.Random(self.seed)


    
    
    

    def validate_pacgums(self):
        
        pacgum_level = ( len(self.grid[0]) * len(self.grid) ) - 18 - 4
        
        
        
        if self.num_pacgums > pacgum_level :
            self.num_pacgums = pacgum_level


        
    def width_42(self) :
        for row in self.grid :
            for col in row :
                if col == 15 :
                    a = row.index(15)
                    b = len(row) -  row[::-1].index(15)
                    return b - a
            
    
    def height_42(self):
        
        a = [1 for row in self.grid if 15 in row]
        
        return len(a)

    def start_42(self):
        for row_idx , row in enumerate(self.grid):
            for col_idx , col in enumerate(row):
                if col == 15 :
                    return (row_idx , col_idx)
    
    def get_pos_player(self):
        
        width_42 = self.width_42()
        height_42 = self.height_42()
        
        start_y , start_x = self.start_42()
        
        return (start_y + (height_42 // 2) , start_x + (width_42 // 2))

    
    def get_ghost_position(self , name : str):
        
        width = len(self.grid[0])
        height = len(self.grid)
        
        if name.lower().strip() == "blinky" :
            return (0 , 1)
        
        elif name.lower().strip() == "pinky":
            return (0 , width - 2)
        
        elif name.lower().strip() == "inky":
            return (height - 1 , 1)
        
        elif name.lower().strip() == "clyde":
            return (height - 1 , width - 2)


        
    def generate_pacgums(self):
        
        inacceptable_pos = [self.get_pos_player() ,
                            (0 , 0) ,
                            (0 , 1),
                            (0 , len(self.grid[0]) - 1),
                            (0 , (len(self.grid[0]) - 2)),
                            (len(self.grid) - 1 , 0 ) ,
                            (len(self.grid) - 1 , 1 ) ,
                            (len(self.grid) - 1, len(self.grid[0]) - 1),
                            (len(self.grid) - 1, len(self.grid[0]) - 2)
                            ]
        
        eligible_cells = []
        
        for row_idx , row in enumerate(self.grid):
            
            for col_idx , col in enumerate(row) :
                
                if col != 15 and not ((row_idx , col_idx) in inacceptable_pos ) :
                    
                    eligible_cells.append((row_idx , col_idx))
        
        
        return random.sample(eligible_cells , self.num_pacgums)
    
        
    def generate_super_pacgums(self):
            
            width = len(self.grid[0])
            height = len(self.grid)
            
            return [(0 , 0) , 
                (0 , width - 1),
                (height - 1 , 0) ,
                (height - 1  , width - 1)
                               ]
        
    

    
    

# [1 , 2 , 3 , 4 , 5 , 6]


