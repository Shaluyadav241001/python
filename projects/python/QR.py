 # create QR code using python.
import qr
img = qr.make("https://www.youtube.com/@ShaluYadav-c9t")    
img.save("youtube_qr.png")              