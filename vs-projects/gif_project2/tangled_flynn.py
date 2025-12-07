import imageio.v3 as iio

filenames = ['download(1).jpg', 'download(2).jpg']
images = [ ]

for filename in filenames:
  images.append(iio.imread(filename))

iio.imwrite('team.gif', images, duration = 500, loop = 0)
