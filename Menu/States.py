import time

class Screen_State :

    MENU = "menu"
    PLAYING = "playing"
    HIGHSCORES = "highscores"
    INSTRUCTIONS = "instructions"
    EXIT = "exit"



class GameState :
    
    def __init__(self ,
                 score ,
                 lives ,
                 level ,
                 remaining_time
                 ):
        self.score = score
        self.lives = lives
        self.level = level

        self.start_time = None
        self.max_time = remaining_time
        self.remaining_time = remaining_time
        

    def start_timer(self):
        self.start_time = time.time()


    
    def update_timer(self) :
        
        if self.start_time is None :
            return
        
        diff_time = int(time.time() - self.start_time )
        
        
        self.remaining_time = self.max_time - diff_time
    