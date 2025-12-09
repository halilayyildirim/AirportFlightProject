import streamlit as st 
import pandas as pd 
from sqlalchemy import create_engine
import time
import plotly.express as px 

st.set_page_config(page_title="Antalya Uçuş Paneli",layout="wide",page_icon="✈️")
col_header1,col_header2=st.columns([8,1])
with col_header1:
    st.title("Antalya Havalimanı Canlı Takip")
with col_header2:
    if st.button("Yenile"):
        st.rerun()    
db_url='postgresql://airflow:1234@postgres:5432/airflow'
def veriyi_getir():
    engine=create_engine(db_url)
    query="SELECT * FROM flights"
    df=pd.read_sql(query,engine)
    if df.empty:
        st.warning("tablo boş")
        return pd.DataFrame()
    else:
        return df

df=veriyi_getir()

if not df.empty:
    st.markdown("Günlük Özet")
    col1,col2,col3,col4=st.columns(4)

    toplam_ucus=len(df)
    rotarli_ucus=len(df[df["Rotar_Dk"]>0])
    zamaninda=toplam_ucus-rotarli_ucus

    if rotarli_ucus>0:
        ortalama_rotar=df[df["Rotar_Dk"]>0]["Rotar_Dk"].mean()
    else:
        ortalama_rotar=0
    col1.metric("toplam uçuş sayısı",toplam_ucus)
    col2.metric("rotarlı uçuş",rotarli_ucus)
    col3.metric("zamanında uçuş",zamaninda)
    col4.metric("ortalama rotar",ortalama_rotar)
    st.markdown("Günlük Veriler")
    
    col_grafik1,col_grafik2=st.columns(2)
    
    with col_grafik1:
        st.subheader("Hava Yoğunluğu")
        havayolu_df=df["Havayolu"].value_counts().reset_index()
        havayolu_df.columns=["Havayolu","Uçuş Sayısı"]
        fig1=px.bar(havayolu_df,x="Havayolu",y="Uçuş Sayısı",color="Uçuş Sayısı",template="plotly_dark")
        st.plotly_chart(fig1,use_container_width=True)

    with col_grafik2:
        st.subheader("Uçuş Durumları")
        durum_df=df["Durum"].value_counts().reset_index()
        durum_df.columns=["Durum","Adet"]


        fig2=px.pie(durum_df,values="Adet",names="Durum",title="Uçuş Durumları",hole=0.4,template="plotly_dark")
        st.plotly_chart(fig2,use_container_width=True)

    st.markdown("Uçuş Listesi")
    gosterilecek_sutunlar=["Tarih","Havayolu","Ucus_No","Kalkis_Yeri","Varis_Yeri","Planlanan_Saat","Durum", "Rotar_Dk"]  
    mevcut_sutunlar=[c for c in gosterilecek_sutunlar if c in df.columns]
    st.dataframe(df[mevcut_sutunlar],use_container_width=True,hide_index=True)

else:
    st.info("veritabanı boş")


