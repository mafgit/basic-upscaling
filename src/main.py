from eight_neighbor import eight_neighbor_upscaling
from nearest import nearest_upscaling

path = "assets/original.png"

eight_neighbor_upscaling(path)
nearest_upscaling(path)

from downscale import downscale

downscale(path, 45, 45)