#9.3
from PIL import Image, ImageDraw, ImageFont
image = Image.open('lain.jpg')
imagedr=ImageDraw.Draw(image)
try:
    font = ImageFont.truetype("arial.ttf", 36)
except IOError:
    font = ImageFont.load_default()
imagedr.text((50, 70), "yuppie:]", font=font, fill=(255, 255, 0))
image.save('result_watermark.png')
image.show()