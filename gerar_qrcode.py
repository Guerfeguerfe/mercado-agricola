import qrcode

url = "https://mercado-agricola.onrender.com/join/vidumige"

img = qrcode.make(url)

img.save("QR_Mercado_Agro.png")

print("QR Code criado com sucesso!")