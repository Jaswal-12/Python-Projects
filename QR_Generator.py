import qrcode as qr

data = "https://github.com/Jaswal-12/Python-Projects"

img = qr.make(data)
img.save("Python-QR.png")

print("QR Code generated successfully!")
