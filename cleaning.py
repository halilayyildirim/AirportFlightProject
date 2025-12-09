import requests
import pandas as pd
import json


url="http://api.aviationstack.com/v1/flights?access_key=f3ea702fa01e01c8e6e37b2cdebcee7a"


print("veri çekiliyor...")
response = requests.get(url)
data_listesi = response.json()['data']


df = pd.json_normalize(data_listesi)


secilecek_sutunlar = [
    'flight_date',
    'airline.name',
    'flight.number',
    'departure.airport',
    'departure.scheduled', 
    'arrival.airport',
    'flight_status',
    'departure.delay'
]


mevcut_olanlar = [col for col in secilecek_sutunlar if col in df.columns]
df_final = df[mevcut_olanlar].copy()


yeni_isimler = {
    'flight_date': 'Tarih',
    'airline.name': 'Havayolu',
    'flight.number': 'Ucus_No',
    'departure.airport': 'Kalkis_Yeri',
    'departure.scheduled': 'Planlanan_Saat',
    'arrival.airport': 'Varis_Yeri',
    'flight_status': 'Durum',
    'departure.delay': 'Rotar_Dk'
}
df_final.rename(columns=yeni_isimler, inplace=True)


if 'Rotar_Dk' in df_final.columns:
    df_final['Rotar_Dk'] = df_final['Rotar_Dk'].fillna(0)


df_final.fillna("Belirsiz", inplace=True)


print(f"Toplam {len(df_final)} uçuş işlendi.")
print(df_final.head(10))


df_final.to_csv('temiz_ucus_verileri.csv', index=False)
