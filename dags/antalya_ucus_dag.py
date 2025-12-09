from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import requests
import pandas as pd
from sqlalchemy import create_engine
import pendulum

def etl_islemi():
    api_key = "f3ea702fa01e01c8e6e37b2cdebcee7a" 
    conn_str = 'postgresql://airflow:1234@postgres:5432/airflow'
    url_kalkis = f"http://api.aviationstack.com/v1/flights?access_key=f3ea702fa01e01c8e6e37b2cdebcee7a&dep_iata=AYT&limit=50"
    url_varis = f"http://api.aviationstack.com/v1/flights?access_key=f3ea702fa01e01c8e6e37b2cdebcee7a&arr_iata=AYT&limit=50"
    try:
        veri_kalkis = requests.get(url_kalkis).json().get('data', [])
        veri_varis = requests.get(url_varis).json().get('data', [])
        tum_veriler = veri_kalkis + veri_varis
    except Exception as e:
        
        return

    if not tum_veriler:
        
        return
    df = pd.json_normalize(tum_veriler)
    
    secilecek = ["flight_date", "airline.name", "flight.number", "departure.airport", 
                 "departure.scheduled", "arrival.airport", "flight_status", "departure.delay"]
    
    mevcut = [c for c in secilecek if c in df.columns]
    df_final = df[mevcut].copy()
    
    yeni_isimler = {
        "flight_date": "Tarih", "airline.name": "Havayolu", "flight.number": "Ucus_No",
        "departure.airport": "Kalkis_Yeri", "departure.scheduled": "Planlanan_Saat",
        "arrival.airport": "Varis_Yeri", "flight_status": "Durum", "departure.delay": "Rotar_Dk"
    }
    df_final.rename(columns=yeni_isimler, inplace=True)
    
    if "Rotar_Dk" in df_final.columns:
        df_final["Rotar_Dk"] = df_final["Rotar_Dk"].fillna(0)
    df_final = df_final.fillna("belirsiz")
    
    try:
        engine = create_engine(conn_str)
        df_final.to_sql('flights', engine, if_exists='replace', index=False)
        print(f"✅ {len(df_final)} satır başarıyla kaydedildi")
    except Exception as e:
        print(f"Veritabanı Hatası: {e}")


default_args = {
    'owner': 'Antalya_Veri_Ekibi',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='antalya_ucus_takip_v1',     
    default_args=default_args,
    description='Antalya Havalimanı Otomatik Takip Sistemi',
    start_date=pendulum.datetime(2023, 1, 1, tz="UTC"),
    schedule_interval='0 9 * * *',  
    catchup=False,
) as dag:

    
    gorev = PythonOperator(
        task_id='ucus_verilerini_indir_ve_kaydet',
        python_callable=etl_islemi
    )

    gorev