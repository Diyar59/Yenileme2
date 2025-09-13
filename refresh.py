import webbrowser
import time
import random

# Yenilenecek sayfa
url = "https://www.letgo.com/ad/1716763181"

while True:
    webbrowser.open(url, new=0)  # mevcut sekmede açar
    print("Sayfa yenilendi:", url)
    
    # 6 ile 10 saniye arasında rastgele bekler
    bekleme = random.randint(6, 10)
    time.sleep(bekleme)
