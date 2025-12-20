import PIL 
from PIL import Image
import os
os.chdir('task_1\imgs')
directory = os.getcwd()
whats_inside = os.listdir()

#for i in range(len(whats_inside)):
#    with Image.open(whats_inside[i]) as img:
#        img.load()
#    img.show()
with Image.open(whats_inside[0]) as img:
    img.load()
resize_img = img.resize((300,300))
img.show()
resize_img.show()
resize_img.save("test.png")