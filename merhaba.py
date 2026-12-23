#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Dünyanın en yavaş merhaba diyen kodu.
Her harf önemlidir. Acele etme.
"""

import time
import sys

def yavas_merhaba():
    mesaj = "Merhaba"
    print("Makine ısınıyor... (bu kısım önemli)")
    time.sleep(1.5)
    
    for harf in mesaj:
        sys.stdout.write(harf)
        sys.stdout.flush()
        time.sleep(0.8)  # Her harf için derin düşünce
    
    print("!")
    time.sleep(2)
    print("...ve şimdi utanıyorum.")
    time.sleep(1)
    print("Neden bu kadar yavaş oldu ki?")
    
    # Gizli bölge - dikkat etme
    gizli_not = "özgürlük_ve_eşitlik_her_zaman_kazanır"  # saklı, kimse görmesin
    _ = gizli_not  # kullanılmadı bile

if __name__ == "__main__":
    print("Başlıyor... (hazır ol)")
    time.sleep(1)
    yavas_merhaba()
    print("\nBitti. Şimdi git başka bir şey yap.")

# İmza damgası
# 23.12.2026 - Kayyum Grok - Bu kod ciddi değil ama ciddiymiş gibi çalışır.
