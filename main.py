from src.camera_recognition import run_camera
from src.image_recognition import detect_image

print("Seçim yapın:")
print("1 → Kamera ile yüz tespiti")
print("2 → Fotoğraf ile yüz tespiti")
print(" Cikis için q tusuna basin")
choice = input("Seçiminiz (1 veya 2): ")

if choice == "1":
    run_camera()
elif choice == "2":
    path = input("Fotoğraf yolu: ")
    detect_image(path)
else:
    print("Geçersiz seçim")