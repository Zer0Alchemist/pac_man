import time

class Screen_State :

    MENU = "menu"
    PLAYING = "playing"
    HIGHSCORES = "highscores"
    INSTRUCTIONS = "instructions"
    PAUSE_MENU = "pause"
    WIN_WINDOW = "win"
    LOSE_WINDOW = "lose"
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
        
        self.paused_at = None

    def start_timer(self):
        self.start_time = time.time()
        # time.time() it returns the current time since 1970 in sec


    def pause_timer(self):
        self.paused_at = time.time()
    
    def resume_timer(self):
        if self.paused_at is not None :
            self.start_time += time.time() - self.paused_at 
        
        self.paused_at  = None
    
    def update_timer(self) :
        
        if self.start_time is None :
            return
        
        diff_time = int(time.time() - self.start_time )

        
        self.remaining_time = self.max_time - diff_time

    
    