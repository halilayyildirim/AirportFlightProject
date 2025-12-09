import requests
import pandas as pd 
from sqlalchemy import create_engine

url="http://api.aviationstack.com/v1/flights?access_key=f3ea702fa01e01c8e6e37b2cdebcee7a&dep_iata=AYT&limit=100"
db_sifresi="1234"
response=requests.get(url)
data_listesi=response.json()["data"]
df=pd.json_normalize(data_listesi)
secilecek_sutunlar=[
    "flight_date",
    "airline.name",
    "flight.number",
    "departure.airport",
    "departure.scheduled",
    "arrival.airport",
    "flight_status",
    "departure.delay"
]
mevcut_olanlar=[col for col in secilecek_sutunlar if col in df.columns]
df_final=df[mevcut_olanlar].copy()
yeni_isimler={
    "flight_date":"Tarih",
    "airline.name":"Havayolu",
    "flight.number":"Ucus_No",
    "departure.airport":"Kalkis_Yeri",
    "departure.scheduled":"Planlanan_Saat",
    "arrival.airport":"Varis_Yeri",
    "flight_status":"Durum",
    "departure.delay":"Rotar_Dk"
}
df_final.rename(columns=yeni_isimler,inplace=True)
if "Rotar_Dk" in df_final.columns:
    df_final["Rotar_Dk"]=df_final["Rotar_Dk"].fillna(0)

df_final=df_final.fillna("Belirsiz")
conn_str='postgresql://postgres:1234@db:5432/antalya_ucus_db'
db_connection=create_engine(conn_str)
df_final.to_sql(name="flights",con=db_connection,if_exists="replace",index=False)
print("işlem başarılı")

