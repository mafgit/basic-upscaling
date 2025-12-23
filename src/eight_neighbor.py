from PIL import Image
import numpy as np


def eight_neighbor_upscaling(path: str):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    pixels = img.load()
    if pixels is None:
        raise Exception("Image is empty")
    new_w, new_h = w * 2 - 1, h * 2 - 1
    new_pixels = np.full((new_h, new_w, 3), -1, dtype=np.int16)

    # 1: copying to new bigger array
    for y in range(h):
        for x in range(w):
            pixel = pixels[x, y]
            new_y, new_x = y * 2, x * 2
            new_pixels[new_y, new_x] = pixel

    def is_pixel_empty(pixels: np.ndarray, idx: tuple[int, int]):
        return np.all(pixels[idx] == (-1, -1, -1))

    def add_pixels(pixel1: tuple[int, int, int], pixel2: tuple[int, int, int]):
        return (pixel1[0] + pixel2[0], pixel1[1] + pixel2[1], pixel1[2] + pixel2[2])

    def average_total_pixel(total_pixel: tuple[int, int, int], length):
        return (int(total_pixel[0] / max(length, 1)), int(total_pixel[1] / max(length, 1)), int(total_pixel[2] / max(length, 1)))

    # 2: filling empty spaces
    for y in range(new_h):
        for x in range(new_w):
            if not is_pixel_empty(new_pixels, (y, x)):  # or better loop pattern to not need to check is_empty
                continue

            left = (y, x - 1)
            right = (y, x + 1)
            top = (y - 1, x)
            bottom = (y + 1, x)
            top_left = (y - 1, x - 1)
            top_right = (y - 1, x + 1)
            bottom_left = (y + 1, x - 1)
            bottom_right = (y + 1, x + 1)

            positions = [left, right, top, bottom, top_left, top_right, bottom_left, bottom_right]
            valid_positions = 0

            new_color = (0, 0, 0)
            for pos in positions:
                if pos[0] < 0 or pos[0] >= new_h or pos[1] < 0 or pos[1] >= new_w or is_pixel_empty(new_pixels, pos):
                    continue

                valid_positions += 1
                color = new_pixels[pos]
                new_color = add_pixels(new_color, color)

            new_color = average_total_pixel(new_color, valid_positions)
            new_pixels[y, x] = new_color

    # 3: saving
    new_img = Image.fromarray(new_pixels.astype("uint8"), "RGB")
    new_img.putdata([tuple(pixel) for pixel in new_pixels.reshape(-1, 3)])
    new_img.save("assets/upscaled (eight neighbor).png")
