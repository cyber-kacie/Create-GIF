# renamed imageio.v3 to "iio" moving forward
# code whenever working on this project - source ~/gif-project/bin/activate - then use python, not /opt/homebrew/bin/python3

import imageio.v3 as iio
import numpy as np
from PIL import Image

filenames = ['piplup1.png', 'piplup2.png', 'piplup3.png']
size = Image.open(filenames[0]).size
images = []

for filename in filenames:
    img = Image.open(filename).convert('RGBA').resize(size)
    background = Image.new('RGBA', size, 'white')
    background.alpha_composite(img)
    images.append(np.array(background.convert('RGB')))

iio.imwrite('team.gif', images, duration = 500, loop = 0)