### Pygame foundamentals


## Creating a window 

screen = pygame.display.set_mode((700 , 700))
pygame.display.set_caption("Test")

running = True 

while running :

    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            running = False

pygame.quit()


## How to draw a text 


text_font = pygame.font.SysFont("Arial" , 16)


def draw_text(text , font , text_col , x , y) :
    img = font.render(text , True , text_col)
    screen.blit(img , (x , y))

## the difference between screen.blit(surface , dest) and pygame.display.flip() and pygame.display.update()

screen.blit(surface , dest) it copies bytes from a surface to the screen but it doesn't update the screen

pygame.display.flip() it updates the  whole screen like buffering 

pygame.display.update() it updates the whole screen and it can also update a specific region from the screen 
and cannot be used with an OpenGL display mode



### The structure of the project 


## Game Loop class (App)

    def init
    def game_loop


## Window classes

    # Class Menu
        def init
        handle_event
        print
    # Class WinLose (win and game over windows)

        def init
        print

    # Class HighScores (for the last file .json)
        def init
        def handle_event
        print

    # Class Game Screen (for the maze and the HUD)
        def init
        def handle_event
        rendering of maze and HUD
    
    # class Instructions
        def init
        print_image


## Entities 

    # class Player

    # class Ghost

# class Level

    # def init
    # 

## States

    # class State

    # class Position
    # class Game_state


