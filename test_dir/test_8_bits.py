from pathlib import Path
from PIL import Image

ASSETS_DIR = Path("assets")
PACMAN_SIZE = 30
GHOST_SIZE = 35

# Colors matching the screenshot palette
TRANSPARENT = (0, 0, 0, 0)
YELLOW = (255, 255, 85, 255)
RED = (224, 32, 32, 255)
CYAN = (32, 184, 240, 255)
ORANGE = (240, 144, 48, 255)
PINK = (248, 152, 200, 255)
EYE_WHITE = (255, 255, 255, 255)
PUPIL_BLUE = (32, 80, 208, 255)

# 14x14 chunky Pac-Man facing RIGHT (matching the screenshot's proportions)
# 0 = transparent, 1 = yellow
PACMAN_RIGHT_14x14 = [
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
]

# 14x14 closed Pac-Man circle
PACMAN_CIRCLE_14x14 = [
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
]

# 14x14 ghost base with pupils looking RIGHT
# 0 = transparent, 1 = body color, 2 = white sclera, 3 = blue pupil
GHOST_LOOK_RIGHT_14x14 = [
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 2, 2, 1, 1, 1, 2, 2, 1, 1, 0],
    [1, 1, 1, 2, 2, 3, 2, 1, 2, 2, 3, 2, 1, 1],
    [1, 1, 1, 2, 2, 3, 2, 1, 2, 2, 3, 2, 1, 1],
    [1, 1, 1, 1, 2, 2, 1, 1, 1, 2, 2, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1],
    [1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1],
]

# 14x14 ghost base with pupils looking LEFT
GHOST_LOOK_LEFT_14x14 = [
    [0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0],
    [0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 2, 2, 1, 1, 1, 2, 2, 1, 1, 1, 0],
    [1, 1, 2, 3, 2, 2, 1, 2, 3, 2, 2, 1, 1, 1],
    [1, 1, 2, 3, 2, 2, 1, 2, 3, 2, 2, 1, 1, 1],
    [1, 1, 1, 2, 2, 1, 1, 1, 2, 2, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1],
    [1, 1, 0, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1],
]


def render_grid(grid: list[list[int]], palette: dict[int, tuple[int, int, int, int]]) -> Image.Image:
    h, w = len(grid), len(grid[0])
    img = Image.new("RGBA", (w, h), TRANSPARENT)
    for y, row in enumerate(grid):
        for x, val in enumerate(row):
            if val in palette:
                img.putpixel((x, y), palette[val])
    return img


def save_scaled(img: Image.Image, target_size: int, filename: str) -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    scaled = img.resize((target_size, target_size), resample=Image.Resampling.NEAREST)
    out_path = ASSETS_DIR / filename
    scaled.save(out_path)
    assert scaled.size == (target_size, target_size)
    print(f"Saved {out_path} ({target_size}x{target_size})")


def generate_all() -> None:
    pac_palette = {1: YELLOW}
    pac_right = render_grid(PACMAN_RIGHT_14x14, pac_palette)

    save_scaled(pac_right, PACMAN_SIZE, "pac_man_right.png")
    save_scaled(pac_right.transpose(Image.Transpose.FLIP_LEFT_RIGHT), PACMAN_SIZE, "pac_man_left.png")
    save_scaled(pac_right.transpose(Image.Transpose.ROTATE_90), PACMAN_SIZE, "pac_man_up.png")
    save_scaled(pac_right.transpose(Image.Transpose.ROTATE_270), PACMAN_SIZE, "pac_man_down.png")
    save_scaled(render_grid(PACMAN_CIRCLE_14x14, pac_palette), PACMAN_SIZE, "pac_man_circle.png")

    ghosts = [
        ("blinky.png", RED, GHOST_LOOK_RIGHT_14x14),    # Top-left -> looking right
        ("pinky.png", PINK, GHOST_LOOK_LEFT_14x14),     # Top-right -> looking left
        ("inky.png", CYAN, GHOST_LOOK_RIGHT_14x14),     # Bottom-left -> looking right
        ("clyde.png", ORANGE, GHOST_LOOK_LEFT_14x14),   # Bottom-right -> looking left
    ]

    for filename, body_color, grid in ghosts:
        palette = {1: body_color, 2: EYE_WHITE, 3: PUPIL_BLUE}
        ghost_img = render_grid(grid, palette)
        save_scaled(ghost_img, GHOST_SIZE, filename)


if __name__ == "__main__":
    generate_all()