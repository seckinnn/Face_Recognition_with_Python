Face Detection & Recognition (Python)

Bu proje, Python ve OpenCV kullanarak gerçek zamanlı yüz tespiti yapar.
İçerisinde yüz tanıma modülü bulunmaktadır. Python 3.11 üzerinde hata alıyor.
Python 3.14 kullandığım için kurmadım ama kodlar içerisinde bulunmaktadır 

🚀 Özellikler
✅ Kamera ile yüz tespiti
✅ Fotoğraf üzerinden yüz tespiti
✅ OpenCV ile yüzleri dikdörtgen içine alma
✅ Python 3.14 ile uyumlu
✅ Modüler ve anlaşılır yapı

🧩 Kullanılan Teknolojiler ve Paketler

Paket	Açıklama
opencv-python	Kamera ve görüntü işleme
numpy	Matematiksel işlemler
face_recognition (opsiyonel)	Yüz tanıma
dlib (opsiyonel)	Yüz tanıma ve landmark tespiti
cmake (opsiyonel)	dlib derlemesi için gerekli
boost (opsiyonel)	dlib bazı sürümlerinde gerekebilir

Not: Windows kullanıcıları için Visual Studio Build Tools ve CMake kurulu olmalıdır. Linux/Mac kullanıcıları için genellikle cmake ve boost paketleri yeterlidir.

🏗️ Modüler Klasör Yapısı

Face-Detection-Python/
│
├── dataset/           # Fotoğraflarınızı buraya ekleyebilirsiniz 
├── src/
│   ├── camera_detector.py  # Kamera ile yüz tespiti
│   └── image_detector.py   # Fotoğraf üzerinden yüz tespiti
├── main.py                 # Projenin çalıştırılabilir ana dosyası
├── requirements.txt        # Gerekli paketler
└── README.md

⚡ Kurulum

git clone <repo-link>
cd Face-Detection-Python
pip install -r requirements.txt

⚡ Kullanım

python main.py

Program çalıştırıldığında seçim yapın:
1 → Kamera ile yüz tespiti
2 → Fotoğraf ile yüz tespiti
Q → Cikis tuşu




