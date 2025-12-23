from PIL import Image
import numpy as np


def downscale(path: str, new_w: int, new_h: int):
    img = Image.open(path).convert("RGB")
    pixels = np.array(img).astype(np.uint16)
    if pixels is None:
        raise Exception("Image is empty")

    w, h = img.size

    if new_w == w and new_h == h:
        return

    if new_w > w or new_h > h:
        raise Exception("New dimensions must not be larger than original")

    output = pixels.copy()

    # width downscaling
    if new_w != w:
        kernel_size = w - new_w + 1

        for row in range(h):
            for col in range(new_w):
                avg = (0, 0, 0)
                for j in range(col, col + kernel_size):
                    p: tuple = pixels[row, j]
                    avg = (avg[0] + p[0], avg[1] + p[1], avg[2] + p[2])

                avg = (avg[0] // kernel_size, avg[1] // kernel_size, avg[2] // kernel_size)
                output[row, col] = avg

        pixels = output.copy()

    # height downscaling
    if new_h != h:
        kernel_size = h - new_h + 1

        for col in range(new_w):
            for row in range(new_h):
                avg = (0, 0, 0)
                for i in range(row, row + kernel_size):
                    p: tuple = pixels[i, col]
                    avg = (avg[0] + p[0], avg[1] + p[1], avg[2] + p[2])

                avg = (avg[0] // kernel_size, avg[1] // kernel_size, avg[2] // kernel_size)
                output[row, col] = avg

    new_img = Image.fromarray(output[:new_h, :new_w, :].astype("uint8"), "RGB")
    new_img.save(f"assets/downscaled.png")
