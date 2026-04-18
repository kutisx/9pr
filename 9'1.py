#9.1
from PIL import Image
image = Image.open('okaruns-happy-happy-cat-v0-gsrkewd1az8f1.gif')
image.show()
print(f"Имя файла: {image.filename}")
print(f"Формат: {image.format}")
print(f"Размер: {image.width} х {image.height}")
print(f"Модель: {image.mode}")