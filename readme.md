# ✈️ Antalya Havalimanı (AYT) Uçuş Takip Sistemi

Bu proje, Antalya Havalimanı'ndaki uçuş verilerini anlık olarak çeken, işleyen ve görselleştiren uçtan uca bir data engineering projesidir.

## 🏗️ Mimari ve Teknolojiler

Proje, modern veri teknolojileri kullanılarak **Docker** üzerinde konteynerize edilmiştir.

* **Extract (Veri Çekme):** Python & AviationStack API
* **Transform (Dönüştürme):** Pandas
* **Load (Yükleme):** PostgreSQL
* **Orchestration (Otomasyon):** Apache Airflow
* **Visualization (Görselleştirme):** Streamlit
* **Infrastructure:** Docker & Docker Compose

## 🚀 Kurulum ve Çalıştırma

Projeyi kendi bilgisayarınızda çalıştırmak için:

1.  Repoyu klonlayın:
    ```bash
    git clone https://github.com/halilayyildirim/airportflightproject.git
    cd airportflightproject
    ```

2.  Docker konteynerlerini ayağa kaldırın:
    ```bash
    docker-compose up -d --build
    ```

3.  Servislere erişin:
    * **Airflow Arayüzü:** `http://localhost:8080` (Kullanıcı: admin, Şifre: admin)
    * **Streamlit Dashboard:** `http://localhost:8501`
    * **PostgreSQL:** `localhost:5433`


---
*Geliştirici: Halil Ayyıldırım*