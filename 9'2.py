#9.2
from PIL import Image
image = Image.open('lain.jpg')
image.show()
res_img = image.reduce(3)
res_img.save('lain_v1.jpg')
print(f"Размер: {image.width} х {image.height}")
print(f"Размер: {res_img.width} х {res_img.height}")

flip_img= image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
flip_img.save('lain_v2.jpg')
flip_img.show()

flip_img2= image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
flip_img2.save('lain_v3.jpg')
flip_img2.show()