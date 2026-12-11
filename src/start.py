from PIL import Image

imgLink = input("Insert the absolute path of your image here :")
img = Image.open(imgLink)

img.show()