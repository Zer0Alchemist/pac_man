# import pygame


# pygame.init()


# screen = pygame.display.set_mode((1400 , 800))
# pygame.display.set_caption("pac_man")

# clock = pygame.time.Clock()


# running = True

# while (running):

#     for event in pygame.event.get():
#         if event.type == pygame.QUIT :
#             running = False

#     clock.tick(60)

#     previous_time = clock.get_time()
#     fps = clock.get_fps()

#     print(previous_time)
#     print(fps)


# pygame.quit()

# lines = [
#     "{\n",
#     '    "highscore_filename": "highscores.json",\n',
#     '    "lives": ,\n',
#     '    "pacgum" : 42,\n',
#     '    "points_per_pacgum": 10,\n',
#     '    "points_per_super_pacgum": 50,\n',
#     '    "points_per_ghost": 200,\n',
#     '    "seed": 42,\n',
#     '    "level_max_time": 90,\n',
#     '    "level": [\n',
#     '        { "width": 15, "height": 15 },\n',
#     '        { "width": 15, "height": 15 },\n',
#     '        { "width": 16, "height": 16 },\n',
#     '        { "width": 17, "height": 17 },\n',
#     '        { "width": 18, "height": 18 },\n',
#     '        { "width": 19, "height": 19 },\n',
#     '        { "width": 20, "height": 20 },\n',
#     '        { "width": 21, "height": 21 },\n',
#     '        { "width": 22, "height": 22 },\n',
#     '        { "width": 23, "height": 23 }\n',
#     "    ]\n",
#     "}",
# ]

# print(lines)

# lines = "".join(lines)
# print(lines)

# import re

# s = "Hello world"

# pattern = re.compile("world")

# a = pattern.sub("python", s)

# print(pattern.match("Hello World"))
# print(pattern.search("Hello World"))
# print(a)

# pattern = re.compile("^\s*\"\s*lives\s*\"\s*:\s*,$")
# s = '"lives":,'
# print(pattern.search(s))

# lines = re.sub("^\s*\"\s*lives\s*\"\s*:\s*,$" , 'null' , lines)

# s = '"lives:"'
# pattern = "(\"lives:\")"

# a = re.compile(pattern)
# d = a.search(s)

# print(d)
# print(d.group(2))
# print(lines)


# import mazegenerator

# maz_gen1 = mazegenerator.MazeGenerator((14, 10), seed=42)

# maz_gen2 = mazegenerator.MazeGenerator((14, 10), seed=42)


# maze_1 = maz_gen1.generate(seed=1)
# maze_1 = maz_gen1.maze
# maze_2 = maz_gen2.maze

# print("#maze1 :")
# print(maze_1)
# print("#maze2 :")
# print(maze_2)

# a = (
#     (2 , 2, 2),
#     (2 , 1),
#     (10 , 3)
# )
# b = (
#     (2 , 2, 2),
#     (2 , 1),
#     (10 , 3)
# )

# print(id(a))
# print(id(b))

# print("id maze_1 : ", id(maze_1))
# print("id maze_2 : ", id(maze_2))

# if maze_1 == maze_2:
#     print("\nThey are equal \n")



# import pygame

# # Image dimensions (one maze cell)
# WIDTH = 40
# HEIGHT = 40

# pygame.init()

# # Create a surface with transparency
# pacman = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

# # Pac-Man properties
# CENTER = (WIDTH // 2, HEIGHT // 2)
# RADIUS = 18
# COLOR = (255, 255, 0)

# # Draw Pac-Man with an open mouth
# pygame.draw.circle(pacman, COLOR, CENTER, RADIUS)

# # Remove a triangular section to create the mouth
# mouth_points = [
#     CENTER,
#     (CENTER[0] + RADIUS, CENTER[1] - 12),
#     (CENTER[0] + RADIUS, CENTER[1] + 12)
# ]

# pygame.draw.polygon(pacman, (0, 0, 0, 0), mouth_points)

# # Save the image
# pygame.image.save(pacman, "assets/pacman.png")

# pygame.quit()


# a = [1 , 2 , 15 , 3 , 4 , 5 , 15 , 15 , 15 , 15 , 2]

# print(a.index(15))

# print(len(a) -  a[::-1].index(15) - a.index(15))

# import math
# from PIL import Image, ImageDraw


# def generate_pacman(
#     size: int = 30,
#     mouth_angle_deg: float = 35.0,
#     bg_color=(0, 0, 0, 0),  # Transparent background
#     body_color=(255, 215, 0, 255),  # Classic 8-bit yellow
#     eye_color=(0, 0, 0, 255),
#     output_path: str = "assets/pacman_30x30.png",
# ) -> Image.Image:
#     """Generate a crisp 8-bit Pac-Man sprite on a size x size pixel grid."""
#     img = Image.new("RGBA", (size, size), bg_color)
#     draw = ImageDraw.Draw(img)

#     # Center and radius for a clean 30x30 sprite with 1px breathing room
#     cx = (size - 1) / 2.0
#     cy = (size - 1) / 2.0
#     radius = (size / 2.0) - 1.5

#     # Draw full circle first, then carve out the right-facing mouth wedge
#     draw.ellipse(
#         [cx - radius, cy - radius, cx + radius, cy + radius],
#         fill=body_color,
#     )

#     # Mouth polygon: triangle from center extending past the right edge
#     half_mouth = math.radians(mouth_angle_deg)
#     reach = radius * 1.4
#     mouth_poly = [
#         (cx, cy),
#         (cx + reach * math.cos(-half_mouth), cy + reach * math.sin(-half_mouth)),
#         (cx + reach * math.cos(half_mouth), cy + reach * math.sin(half_mouth)),
#     ]
#     draw.polygon(mouth_poly, fill=bg_color)

#     # Add a 2x2 pixel eye on the upper-left side of the head
#     eye_x = int(round(cx - radius * 0.15))
#     eye_y = int(round(cy - radius * 0.45))
#     draw.rectangle([eye_x, eye_y, eye_x + 1, eye_y + 1], fill=eye_color)

#     img.save(output_path)

#     # Optional: save a 10x nearest-neighbor preview (300x300) so it's easy to inspect
#     preview = img.resize((size * 10, size * 10), resample=Image.NEAREST)
#     preview.save("pacman_30x30_preview.png")

#     return img


# if __name__ == "__main__":
#     generate_pacman(size=30)
#     print("Saved pacman_30x30.png (30x30) and pacman_30x30_preview.png (300x300).")


# this part is for drawing the right pacman image and save it

from pathlib import Path
from PIL import Image

# 28x28 pixel grid matching image_44cac7.png
# 0 = transparent, 1 = yellow body, 2 = black eye
PACMAN_GRID = [
    [0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,2,2,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,2,2,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0],
]


def create_pacman(
    size: int = 30,
    output_path: str = "assets/pac_man.png",
    yellow: tuple[int, int, int, int] = (255, 222, 0, 255),
    eye: tuple[int, int, int, int] = (0, 0, 0, 255),
    bg: tuple[int, int, int, int] = (0, 0, 0, 0),
) -> Image.Image:
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # 1. Draw the native 28x28 grid
    grid_h, grid_w = len(PACMAN_GRID), len(PACMAN_GRID[0])
    native = Image.new("RGBA", (grid_w, grid_h), bg)
    for y, row in enumerate(PACMAN_GRID):
        for x, pixel in enumerate(row):
            if pixel == 1:
                native.putpixel((x, y), yellow)
            elif pixel == 2:
                native.putpixel((x, y), eye)

    # 2. Scale to whatever `size` you pass (e.g., 30, 45, 150)
    img = native.resize((size, size), resample=Image.Resampling.NEAREST)
    img.save(dest)
    assert img.size == (size, size)
    return img


if __name__ == "__main__":
    sprite = create_pacman(size=30, output_path="assets/pac_man.png")
    print(f"Saved {sprite.size[0]}x{sprite.size[1]}px sprite to assets/pac_man.png")


# this part is for drawing the up pacman image and save it


from pathlib import Path
from PIL import Image

SIZE = 30

YELLOW = (255, 222, 0, 255)
EYE = (0, 0, 0, 255)
BG = (0, 0, 0, 0)


def build_base_right():
    height = len(PACMAN_GRID)
    width = len(PACMAN_GRID[0])

    base = Image.new("RGBA", (width, height), BG)

    for y, row in enumerate(PACMAN_GRID):
        for x, val in enumerate(row):
            if val == 1:
                base.putpixel((x, y), YELLOW)
            elif val == 2:
                base.putpixel((x, y), EYE)

    return base


def create_pacman_up(output_path="assets/pac_man_up.png"):
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # Rotate right-facing Pac-Man 90 degrees counterclockwise
    up = build_base_right().transpose(Image.Transpose.ROTATE_90)

    # Resize while preserving pixel-art edges
    up = up.resize(
        (SIZE, SIZE),
        resample=Image.Resampling.NEAREST
    )

    up.save(dest)


if __name__ == "__main__":
    create_pacman_up()
    print("Saved assets/pac_man_up.png")



# this part is for drawing the left pacman image and save it


def create_pacman_left(output_path="assets/pac_man_left.png"):
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # Flip horizontally: right -> left
    left = build_base_right().transpose(
        Image.Transpose.FLIP_LEFT_RIGHT
    )

    left = left.resize(
        (30, 30),
        resample=Image.Resampling.NEAREST
    )

    left.save(dest)


if __name__ == "__main__":
    create_pacman_left()
    print("Saved assets/pac_man_left.png")


# this part is for the down pacman :

def create_pacman_down(output_path="assets/pac_man_down.png"):
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # Rotate right-facing Pac-Man 90 degrees clockwise
    down = build_base_right().transpose(
        Image.Transpose.ROTATE_270
    )

    down = down.resize(
        (30, 30),
        resample=Image.Resampling.NEAREST
    )

    down.save(dest)


if __name__ == "__main__":
    create_pacman_down()
    print("Saved assets/pac_man_down.png")

# this part is for the ghosts

from pathlib import Path
from PIL import Image

BLINKY_GRID = [
    [0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,3,3,1,1,2,2,2,2,3,3,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,3,3,1,1,2,2,2,2,3,3,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,0,0,0,0,1,1,0,0,0,0,1,1,1,1,0,0,1,1,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,0,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
]

PALETTE = {
    1: (255, 0, 0, 255),      # Red
    2: (255, 255, 255, 255),  # White eyes
    3: (33, 33, 222, 255),    # Blue pupils
}


def make_test_sprite(output_path: str = "assets/blinky.png", size: int = 150) -> None:
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    h, w = len(BLINKY_GRID), len(BLINKY_GRID[0])
    native = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(BLINKY_GRID):
        for x, val in enumerate(row):
            if val in PALETTE:
                native.putpixel((x, y), PALETTE[val])

    big = native.resize((size, size), resample=Image.Resampling.NEAREST)
    big.save(dest)
    print(f"Saved {dest} with size={big.size}")


if __name__ == "__main__":
    make_test_sprite(size=35)




from pathlib import Path
from PIL import Image

# 28x28 pixel grid for Pinky (classic 8-bit ghost shape)
# 0 = transparent, 1 = pink body, 2 = white sclera, 3 = left-facing pupil
PINKY_GRID = [
    [0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,3,3,2,2,2,2,1,1,3,3,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,3,3,2,2,2,2,1,1,3,3,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,0,0,0,0,1,1,0,0,0,0,1,1,1,1,0,0,1,1,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,0,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
]


def create_pinky_35x35(
    output_path: str = "assets/pinky.png",
    size: int = 35,
    pink: tuple[int, int, int, int] = (255, 184, 255, 255),
    eye_white: tuple[int, int, int, int] = (255, 255, 255, 255),
    pupil: tuple[int, int, int, int] = (33, 33, 222, 255),
    bg: tuple[int, int, int, int] = (0, 0, 0, 0),
) -> Image.Image:
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # 1. Render native 28x28 grid
    h, w = len(PINKY_GRID), len(PINKY_GRID[0])
    native = Image.new("RGBA", (w, h), bg)
    for y, row in enumerate(PINKY_GRID):
        for x, pixel in enumerate(row):
            if pixel == 1:
                native.putpixel((x, y), pink)
            elif pixel == 2:
                native.putpixel((x, y), eye_white)
            elif pixel == 3:
                native.putpixel((x, y), pupil)

    # 2. Scale cleanly to 35x35 with nearest-neighbor (no blur)
    sprite = native.resize((size, size), resample=Image.Resampling.NEAREST)
    sprite.save(dest)
    assert sprite.size == (size, size)
    return sprite


if __name__ == "__main__":
    pinky = create_pinky_35x35("assets/pinky.png", size=35)
    print(f"Saved {pinky.size[0]}x{pinky.size[1]}px sprite to assets/pinky.png")
    


from pathlib import Path
from PIL import Image

# 28x28 pixel grid for Inky (classic 8-bit ghost shape)
# 0 = transparent, 1 = cyan body, 2 = white sclera, 3 = right-facing pupil
INKY_GRID = [
    [0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,3,3,1,1,2,2,2,2,3,3,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,3,3,1,1,2,2,2,2,3,3,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,0,0,0,0,1,1,0,0,0,0,1,1,1,1,0,0,1,1,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,0,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
]


def create_inky_35x35(
    output_path: str = "assets/inky.png",
    size: int = 35,
    cyan: tuple[int, int, int, int] = (0, 255, 255, 255),
    eye_white: tuple[int, int, int, int] = (255, 255, 255, 255),
    pupil: tuple[int, int, int, int] = (33, 33, 222, 255),
    bg: tuple[int, int, int, int] = (0, 0, 0, 0),
) -> Image.Image:
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # 1. Render native 28x28 grid
    h, w = len(INKY_GRID), len(INKY_GRID[0])
    native = Image.new("RGBA", (w, h), bg)
    for y, row in enumerate(INKY_GRID):
        for x, pixel in enumerate(row):
            if pixel == 1:
                native.putpixel((x, y), cyan)
            elif pixel == 2:
                native.putpixel((x, y), eye_white)
            elif pixel == 3:
                native.putpixel((x, y), pupil)

    # 2. Scale cleanly to 35x35 with nearest-neighbor (no blur)
    sprite = native.resize((size, size), resample=Image.Resampling.NEAREST)
    sprite.save(dest)
    assert sprite.size == (size, size)
    return sprite


if __name__ == "__main__":
    inky = create_inky_35x35("assets/inky.png", size=35)
    print(f"Saved {inky.size[0]}x{inky.size[1]}px sprite to assets/inky.png")
    
    
from pathlib import Path
from PIL import Image

# 28x28 pixel grid for Clyde (classic 8-bit ghost shape)
# 0 = transparent, 1 = orange body, 2 = white sclera, 3 = left-facing pupil
CLYDE_GRID = [
    [0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,2,2,2,2,2,2,1,1,2,2,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,3,3,2,2,2,2,1,1,3,3,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,3,3,2,2,2,2,1,1,3,3,2,2,2,2,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,2,2,2,2,1,1,1,1,2,2,2,2,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,1,0,0,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,0,0,0],
    [0,0,0,1,1,1,1,0,0,0,0,1,1,0,0,0,0,1,1,1,1,0,0,1,1,0,0,0],
    [0,0,0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,0,0,0,1,0,0,0],
    [0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
]


def create_clyde_35x35(
    output_path: str = "assets/clyde.png",
    size: int = 35,
    orange: tuple[int, int, int, int] = (255, 184, 82, 255),
    eye_white: tuple[int, int, int, int] = (255, 255, 255, 255),
    pupil: tuple[int, int, int, int] = (33, 33, 222, 255),
    bg: tuple[int, int, int, int] = (0, 0, 0, 0),
) -> Image.Image:
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)

    # 1. Render native 28x28 grid
    h, w = len(CLYDE_GRID), len(CLYDE_GRID[0])
    native = Image.new("RGBA", (w, h), bg)
    for y, row in enumerate(CLYDE_GRID):
        for x, pixel in enumerate(row):
            if pixel == 1:
                native.putpixel((x, y), orange)
            elif pixel == 2:
                native.putpixel((x, y), eye_white)
            elif pixel == 3:
                native.putpixel((x, y), pupil)

    # 2. Scale cleanly to 35x35 with nearest-neighbor (no blur)
    sprite = native.resize((size, size), resample=Image.Resampling.NEAREST)
    sprite.save(dest)
    assert sprite.size == (size, size)
    return sprite


if __name__ == "__main__":
    clyde = create_clyde_35x35("assets/clyde.png", size=35)
    print(f"Saved {clyde.size[0]}x{clyde.size[1]}px sprite to assets/clyde.png")


# d = {
#     "a" : "      highscores.json"
# }


# if d.get("a").strip() != d.get("a") :
#     print(d.get("a").strip())
#     print("there is a space")


 