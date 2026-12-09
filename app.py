from collections import deque
from pathlib import Path
from PIL import Image


def load_square_icon(filename: str):
    path = Path(__file__).resolve().parent / filename

    try:
        with Image.open(path) as source:
            img = source.convert("RGBA")
    except OSError:
        return "🍫"

    width, height = img.size
    pixels = img.load()
    queue = deque()

    def add_background(x, y):
        r, g, b, a = pixels[x, y]
        if a == 0 or min(r, g, b) > 240:
            if (x, y) not in visited:
                visited.add((x, y))
                queue.append((x, y))

    visited = set()
    for x in range(width):
        add_background(x, 0)
        add_background(x, height - 1)
    for y in range(height):
        add_background(0, y)
        add_background(width - 1, y)

    while queue:
        x, y = queue.popleft()
        pixels[x, y] = (0, 0, 0, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < width and 0 <= ny < height:
                add_background(nx, ny)

    bounds = img.getchannel("A").getbbox()
    if bounds is None:
        return "🍫"

    logo = img.crop(bounds)
    logo.thumbnail((120, 120), Image.Resampling.LANCZOS)

    icon = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    icon.paste(logo, ((128 - logo.width) // 2, (128 - logo.height) // 2))
    return icon
