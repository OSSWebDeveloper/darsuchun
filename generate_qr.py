import qrcode

data = "https://itparktown.uz"

qr = qrcode.make(data)

qr.save("certificate_qr.png")

print("QR code yaratildi!")