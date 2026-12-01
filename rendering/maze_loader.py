import mazegenerator


class maze_validation_error(Exception):
    pass


class MazeLoader:

    def __init__(self, width, height, seed):

        self.width = width
        self.height = height
        self.seed = seed

        self.maze_gen = None
        self.grid = None
    
    def validate_maze(self) -> list[list[int]]:
        if not isinstance(self.grid , list) or not self.grid :
            raise maze_validation_error("The grid is not a list or it is empty")

        for row_index , row in enumerate(self.grid) :
            if not isinstance(row , list):
                raise maze_validation_error(f"the row-{row_index} is not of type list")
            if len(row) != self.width:
                raise maze_validation_error(f"the row-{row_index} len is different to the width")
            for val in row :
                if (isinstance(val , bool) or not isinstance(val , int)) or not (val >= 0 and val <= 15) :
                    raise maze_validation_error(f"Invalid cell value {val}")
        
        if (len(self.grid) != self.height):
            raise maze_validation_error(f"different num of rows from the height : {len(self.grid)}")
        
        return self.grid

    def generate_maze(self):
        try :
            self.maze_gen = mazegenerator.MazeGenerator(
                (self.width, self.height), seed=self.seed, perfect=False
            )
            self.grid = self.maze_gen.maze
        except Exception as error :
            raise maze_validation_error(f"maze generator failed : {error}")
        
        return self.validate_maze()
