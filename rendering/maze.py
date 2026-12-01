import pygame

class Maze :

    WALL_OUTER = (77, 89, 115)       # outer blue line
    TOP_HUD_HEIGHT = 100
    BOTTOM_HUD_HEIGHT = 70

    cell_size = 45
    thickness = 2
    clr_42_walls = "white"
    clr_42_cells = (43, 59, 92)
    pac_gum_clr = (64, 224, 208)


    def __init__(self ,
                 size ,
                 screen : pygame.Surface ,
                 grid,
                 pacgums,
                 super_pacgums
                 ):
        self.WIDTH , self.HEIGHT = size
        self.screen  = screen

        self.grid = grid

        self.maze_x , self.maze_y = self.calculate_maze_position()
        self.pacgums = pacgums
        self.super_pacgums = super_pacgums
        

    def calculate_maze_position(self):

        maze_width = len(self.grid[0]) * self.cell_size + self.thickness
        maze_height = len(self.grid) * self.cell_size + self.thickness

        available_height = self.HEIGHT - self.TOP_HUD_HEIGHT - self.BOTTOM_HUD_HEIGHT

        maze_x = (self.WIDTH - maze_width) // 2

        maze_y = self.TOP_HUD_HEIGHT + (available_height - maze_height) // 2

        return (maze_x , maze_y)

    def draw_pixel(self , x , y , color):
        self.screen.set_at((x , y) , color)




    def draw_vertical_line(self , x , y , height , color):
        for i in range(self.thickness):
            for j in range(height + self.thickness):
                self.screen.set_at((x + i , y + j ) , color)

    def draw_horizontal_line(self,x , y , width , color):
        for i in range(self.thickness):
            for j in range(width + self.thickness):
                self.screen.set_at((x + j  , y + i) , color)


    def highlight_42_walls(self):

        for row_index , row in enumerate(self.grid):
            for col_index , val in enumerate(row):

                if val == 15 :
                    x = self.maze_x + col_index * self.cell_size
                    y = self.maze_y + row_index * self.cell_size
                    self.draw_cell(val , x , y , self.clr_42_walls)

    def fill_42_cell(self, x , y):
        for i in range(self.cell_size):
            for j in range(self.cell_size):
                self.draw_pixel(x + j , y + i , self.clr_42_cells)


    def highlight_42_cells(self):

        for row_index , row in enumerate(self.grid):
                for col_index , val in enumerate(row):
        
                    if val == 15 :
                        x = self.maze_x + col_index * self.cell_size
                        y = self.maze_y + row_index * self.cell_size

                        self.fill_42_cell(x , y)
                        

    def draw_cell(self, val , x , y , color):

        if val & 1 :
            self.draw_horizontal_line(x , y , self.cell_size , color)

        if val & 2 :
            self.draw_vertical_line(x + self.cell_size , y , self.cell_size, color)

        if val & 4 :
            self.draw_horizontal_line(x , y + self.cell_size ,self.cell_size, color)

        if val & 8 :
            self.draw_vertical_line(x , y ,self.cell_size, color)


    def draw_maze_cells(self):
        for  row_index, row in enumerate (self.grid):
            for col_index ,  value in enumerate(row) :
                x = self.maze_x + col_index * self.cell_size
                y = self.maze_y + row_index * self.cell_size
                self.draw_cell(value , x , y , self.WALL_OUTER)



    def draw_pacgum(self, x , y , gum_size) :

        for i in range(gum_size):
            for j in range(gum_size):
                self.draw_pixel(x + j , y + i , self.pac_gum_clr)



    def draw_centered_square(self, x , y , gum_size):
        cell_x_center = x + ((self.cell_size - gum_size) // 2)
        cell_y_center = y + ((self.cell_size - gum_size) // 2)

        self.draw_pacgum(cell_x_center , cell_y_center , gum_size)






    def draw_pacgums(self ):
                
        for size in self.pacgums :
            
            y , x = size
            
            y = self.maze_y + y * self.cell_size 
            x = self.maze_x + x * self.cell_size
            
            self.draw_centered_square(x , y , 6)
            
    
    def start_42 (self):
        for  row_idx , row in enumerate(self.grid) :
            for col_idx , col in enumerate(row) :
                if col == 15 :
                    return row_idx , col_idx 

    def height_42(self):
        
        rows_42 = [1 for row in (self.grid)
                            if 15 in row
                            ]

        return len(rows_42)

    def width_42 (self):
        for row  in self.grid :
            for col in row :
                if col == 15 :
                    a = row.index(15)
                    b = len(row) - row[::-1].index(15)
                    
                    return b - a
                    
                
    def get_pos_player(self):
            
            width_42 = self.width_42()
            height_42 = self.height_42()
            
            start_y , start_x = self.start_42()
            
            return (start_y + (height_42 // 2) , start_x + (width_42 // 2))            
               
    def draw_super_pacgums(self):
        
        
        
        available_cells = self.super_pacgums
        
        for y , x in available_cells :
            y = self.maze_y + y * self.cell_size
            x = self.maze_x + x * self.cell_size
            
            self.draw_centered_square(x , y , 12)
        

    def draw_maze(self):

        self.draw_maze_cells()
        self.highlight_42_cells()
        self.highlight_42_walls()

        # self.draw_pacgums()
        # self.draw_super_pacgums()