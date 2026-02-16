"""
We are going to use a Python library like qrcode and convert url to qr
"""
import qrcode


url = input("Enter your url: ")
filename = input("Enter your file name (without an extension): ")

if not(filename.endswith(".png")):
    filename = filename + ".png"

img = qrcode.make(url)
img.save(filename)