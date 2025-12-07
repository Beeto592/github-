from pathlib import Path
import imageio.v3 as iio

# Always use the script's folder, not the terminal's working dir
BASE = Path(__file__).parent.resolve()
print("Script folder:", BASE)

filenames = ['team-pic1.png', 'team-pic2.png']
paths = [BASE / name for name in filenames]

# Show exactly what we’re about to read
print("Will read:", [str(p) for p in paths])

# Sanity check: make sure each file exists BEFORE reading
missing = [str(p) for p in paths if not p.exists()]
if missing:
    raise FileNotFoundError("These files are missing:\n" + "\n".join(missing))

images = [iio.imread(p) for p in paths]
out_path = BASE / 'team.gif'

# imageio.v3 uses seconds per frame
iio.imwrite(out_path, images, duration=0.5, loop=0)
print("✅ GIF created at:", out_path)

