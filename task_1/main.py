from PIL import Image,ImageFilter,ImageFont,ImageDraw
import os
from ImageControl.ImageHandler import ImageHandler
from ImageControl.ImageProcessor import ImageProcessor
os.chdir('imgs')
arr_imgs = os.listdir()
def menu():
    print("-"*50)
    print("Главное меню")
    print("1. Сжать фото(300х300) и сохранить в расширении png")
    print("2. Применить фильтр размытия(Blur) и добавить текст 'Вариант 1'")
    print("0. Выход")
    print("-" * 50)
def PrintImgs():
    for i in range(len(arr_imgs)):
        print(f'{i+1}. {arr_imgs[i]}')
def main():
    while True:
        menu()

        choice = input("Выберите действие")
        if choice == '1':
            print("Доступные фото для сжатия")
            PrintImgs()
            handler = ImageHandler(arr_imgs)
            handler.ImgHand(arr_imgs)
        elif choice == '2':
            print("Доступные фото для блюра и добавления текста '1 вариант'")
            PrintImgs()
            processor = ImageProcessor(arr_imgs)
            processor.ImgProc(arr_imgs)
        elif choice == '0':
            break
        else:
            print("Неверный выбор")

main()
print("end code")





