#9.3
from PIL import Image, ImageFilter
image1 = Image.open('1.jpg')
image2 = Image.open('2.jpg')
image3 = Image.open('3.jpg')
image4 = Image.open('4.jpg')
image5 = Image.open('5.jpg')

fx_img1 = image1.filter(ImageFilter.EMBOSS)
fx_img2 = image2.filter(ImageFilter.SHARPEN)
fx_img3 = image3.filter(ImageFilter.SHARPEN)
fx_img4 = image4.filter(ImageFilter.EMBOSS)
fx_img5 = image5.filter(ImageFilter.SHARPEN)

fx_img1.save('fx_imgs/_1.jpg')
fx_img2.save('fx_imgs/_2.jpg')
fx_img3.save('fx_imgs/_3.jpg')
fx_img4.save('fx_imgs/_4.jpg')
fx_img5.save('fx_imgs/_5.jpg')
