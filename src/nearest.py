from PIL import Image
import numpy as np


def nearest_upscaling(path: str):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    pixels = np.array(img).astype(np.uint8)
    if pixels is None:
        raise Exception("Image is empty")
    new_w, new_h = w * 2, h * 2
    new_pixels = np.full((new_h, new_w, 3), -1, dtype=np.int16)

    for y in range(h):
        for x in range(w):
            pixel = pixels[y, x]
            # print('Old', y, x)
            new_y, new_x = y * 2, x * 2
            new_positions = [(new_y, new_x), (new_y, new_x + 1), (new_y + 1, new_x), (new_y + 1, new_x + 1)]
            # print('New', new_positions, end='\n\n')
            for pos in new_positions:
                new_pixels[pos] = pixel

    new_img = Image.fromarray(new_pixels.astype("uint8"), "RGB")
    new_img.save(f"assets/upscaled (nearest).png")
