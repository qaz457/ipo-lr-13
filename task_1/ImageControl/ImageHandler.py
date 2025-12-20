from PIL import Image
import os


class ImageHandler:
    def __init__(self, arr_imgs):
        self.arr_imgs = arr_imgs

    def ImgHand(self,arr_imgs):
        try:
            choice_img = int(input("Выбирите фото номера из списка"))
            img = Image.open(f'{arr_imgs[choice_img - 1]}')
            img_resize = img.resize((300, 300), Image.Resampling.LANCZOS)
            name = input("Напишите имя сохраняемого файла")
            img_resize.save(f'{name}.png')
            print(f"Фото сохранено с именем {name}.png")
        except:
            print("Фото с таким номером не существует")