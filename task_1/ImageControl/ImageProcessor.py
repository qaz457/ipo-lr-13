from PIL import Image, ImageFilter, ImageDraw

class ImageProcessor:
    def __init__(self, arr_imgs):
        self.arr_imgs = arr_imgs

    def ImgProc(self,arr_imgs):
        try:
            choice_img = int(input("Выбирите фото номера из списка"))
            name = arr_imgs[choice_img - 1]
            img = Image.open(f'{name}')
            blur_img = img.filter(ImageFilter.BLUR)
            draw = ImageDraw.Draw(blur_img)
            draw.text((blur_img.width - 175, blur_img.height - 50), "1 variant", fill=(255, 255, 255))
            blur_img.save(f'{name.split(".")[0]}_blur.png')
            print(f"Фото сохранено с именем {name.split('.')[0]}_blur.png")
        except:
            print("Фото с таким номером не существует")