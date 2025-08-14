
import streamlit as st 
import json
import numpy as np 
import pandas as pd
import plotly.express as px
import plotly.figure_factory as ff
import requests
import re
import plotly.graph_objects as go
import io
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
from PIL import Image
from streamlit_timeline import timeline
from constant import *
from graph_builder import *
from streamlit_player import st_player

st.set_page_config(page_title='mehul gupta\'s portfolio' ,layout="wide",page_icon='👨‍🔬')

st.sidebar.markdown(info['Stackoverflow_flair'],unsafe_allow_html=True)

st.header('My Debut book on Generative AI is out !!')
st.info("""LangChain in your Pocket: Beginner's Guide to Building Generative AI Applications using LLMs""")

st.image('images/book.png')

with st.expander("Book details"):
    st.image('images/amazon.png')
    st.markdown(book_details,unsafe_allow_html=True)
with st.expander("How to buy?"):
    for a,b in books.items():
            st.markdown("""<a href={}><b><u>{}</b></u></a>""".format(b,a),unsafe_allow_html=True)
            
st.subheader('About me')
st.write(info['Brief'])
st.subheader('Career snapshot')
  
with st.spinner(text="Building line"):
    with open('timeline.json', "r") as f:
        data = f.read()
        timeline(data, height=500)


st.subheader('Skills & Tools ⚒️')
def skill_tab():
    rows,cols = len(info['skills'])//skill_col_size,skill_col_size
    skills = iter(info['skills'])
    if len(info['skills'])%skill_col_size!=0:
        rows+=1
    for x in range(rows):
        columns = st.columns(skill_col_size)
        for index_ in range(skill_col_size):
            try:
                columns[index_].button(next(skills))
            except:
                break
with st.spinner(text="Loading section..."):
    skill_tab()


st.subheader('Education 📖')

fig = go.Figure(data=[go.Table(
    header=dict(values=list(info['edu'].columns),
                fill_color='paleturquoise',
                align='left',height=65,font_size=20),
    cells=dict(values=info['edu'].transpose().values.tolist(),
               fill_color='lavender',
               align='left',height=40,font_size=15))])

fig.update_layout(width=750, height=400)
st.plotly_chart(fig)
st.subheader('Research Papers 📝')

def plot_bar():
    
    st.info('Comparing Brute Force approach with the algorithms')
    temp1 = rapid_metrics.loc[['Brute-Force_Printed','printed'],:].reset_index().melt(id_vars=['category'],value_vars=['precision','recall','f1_score'],var_name='metrics',value_name='%').reset_index()
    
    temp2 = rapid_metrics.loc[['Brute-Force_Handwritten','handwritten'],:].reset_index().melt(id_vars=['category'],value_vars=['precision','recall','f1_score'],var_name='metrics',value_name='%').reset_index()
    
    cols = st.columns(2)
    
    fig = px.bar(temp1, x="metrics", y="%", 
             color="category", barmode = 'group')
     
    cols[0].plotly_chart(fig,use_container_width=True)
    
    fig = px.bar(temp2, x="metrics", y="%", 
             color="category", barmode = 'group')
    cols[1].plotly_chart(fig,use_container_width=True)
    
    

def image_and_status_loader(image_list,index=0):
    if index==0:
        img = Image.open(image_list[0]['path'])
        st.image(img,caption=image_list[0]['caption'],width=image_list[0]['width'])
       
    else:
        st.success('C-Cube algorithm for printed prescriptions')
        rapid_metrics.loc[['Brute-Force_Printed','printed'],:].plot(kind='bar')
        cols = st.columns(3)
        for index_,items in enumerate(image_list[0]):
            cols[index_].image(items['path'],caption=items['caption'],use_column_width=True)
     
        
        st.success('3 step filtering algorithm for handwritten algorithms')
        cols = st.columns(3)
        for index_,items in enumerate(image_list[1]):
            cols[index_].image(items['path'],caption=items['caption'],use_column_width=True)
        
        plot_bar()
        
        

def paper_summary(index):
    st.markdown('<h5><u>'+paper_info['name'][index]+'</h5>',unsafe_allow_html=True)
    st.caption(paper_info['role'][index])
    st.caption(paper_info['journal'][index]+' , '+paper_info['publication'][index]+' , '+paper_info['year'][index])
    with st.expander('detailed description'):
        with st.spinner(text="Loading details..."):
                st.write(paper_info['Summary'][index])
                pdfFileObj = open('pdfs/{}'.format(paper_info['file'][index]), 'rb')
                image_and_status_loader(paper_info['images'][str(index)], index)
                if index==0:
                    rpa_metrics['time_improvement'] = rpa_metrics['non-ds']-rpa_metrics['ds']
                    st.markdown('**Time taken per order involving Rx in seconds** (green indicates improvements from baseline)')
                    cols = st.columns(3)
                    for index_, row in rpa_metrics.iterrows():
                        cols[index_].metric(row['category'],str(row['ds'])+'s',delta=str(round(row['time_improvement'],1))+'s' )
                st.download_button('download paper',pdfFileObj,file_name=paper_info['file'][index],mime='pdf')
    


paper_summary(0)
paper_summary(1)

st.subheader('Achievements 🥇')
achievement_list = ''.join(['<li>'+item+'</li>' for item in info['achievements']])
st.markdown('<ul>'+achievement_list+'</ul>',unsafe_allow_html=True)


st.subheader('Medium Profile ✍️')
st.markdown("""<a href={}> access full profile here</a>""".format(info['Medium']), unsafe_allow_html=True)

try:
    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123 Safari/537.36"
    }
    page1 = requests.get(info['Medium'], headers=HEADERS, timeout=15)
    page2 = requests.get(info['publication_url'], headers=HEADERS, timeout=15)

    # Perfil: tolera "1.2k", "12,345", "1.2M"
    m1 = re.search(r'([\d\.,]+\s*[kKmM]?)\s+Followers', page1.text)
    followers = m1.group(1) if m1 else "N/A"

    # Publicação: HTML do Medium varia; limpamos e buscamos um padrão flexível
    clean = re.sub(r'\W+', ' ', page2.text)
    m2 = re.search(r'Followers(?:\s+\w+){0,6}\s+(\d[\d,\.]*)', clean)
    pub_followers = m2.group(1) if m2 else "N/A"

    cols = st.columns(2)
    cols[0].metric('Followers', followers)
    cols[1].metric('Publication followers', pub_followers)
except Exception:
    pass


with st.expander('read my latest blogs below'):
    components.html(embed_component['medium'],height=500)

st.subheader('Youtube ▶️')
st.markdown("""<a href={}> access channel here</a>""".format(info['youtube_url']), unsafe_allow_html=True)

# ---------- YouTube Data API v3 (estável) ----------
import urllib.parse

def _extract_channel_id_from_url(url: str) -> str:
    """Extrai UC... quando a URL é do tipo /channel/UCxxxx."""
    try:
        if "/channel/" in url:
            return url.split("/channel/")[1].split("/")[0].split("?")[0]
    except Exception:
        pass
    return ""

def _resolve_channel_id(api_key: str, url: str) -> str:
    """
    Se a URL já for /channel/UC..., retorna direto.
    Se for @handle, tenta resolver via endpoint 'search' (type=channel).
    """
    cid = _extract_channel_id_from_url(url)
    if cid:
        return cid
    handle = url.rstrip('/').split('/')[-1]  # ex.: '@meu_handle'
    handle = urllib.parse.unquote(handle).lstrip('@')
    if not handle:
        return ""
    try:
        r = requests.get(
            "https://www.googleapis.com/youtube/v3/search",
            params={"part":"snippet","q":handle,"type":"channel","maxResults":1,"key":api_key},
            timeout=15
        )
        js = r.json()
        items = js.get("items", [])
        if items:
            return items[0]["snippet"]["channelId"]
    except Exception:
        pass
    return ""

def _fetch_channel_stats(api_key: str, channel_id: str):
    """Retorna (subs, videos) como strings. Se falhar, ('N/A','N/A')."""
    try:
        r = requests.get(
            "https://www.googleapis.com/youtube/v3/channels",
            params={"part":"statistics","id":channel_id,"key":api_key},
            timeout=15
        )
        js = r.json()
        items = js.get("items", [])
        if not items:
            return "N/A", "N/A"
        stats = items[0].get("statistics", {})
        return stats.get("subscriberCount","N/A"), stats.get("videoCount","N/A")
    except Exception:
        return "N/A", "N/A"

subs, videos = "N/A", "N/A"
try:
    API_KEY = st.secrets["YOUTUBE_API_KEY"]
    CHANNEL_ID = _resolve_channel_id(API_KEY, info['youtube_url'])
    if not CHANNEL_ID:
        st.warning("Não consegui resolver o channel id a partir da URL do YouTube.")
    else:
        subs, videos = _fetch_channel_stats(API_KEY, CHANNEL_ID)
except KeyError:
    st.warning("Faltando YOUTUBE_API_KEY em .streamlit/secrets.toml.")
except Exception:
    st.warning("Falha ao consultar a YouTube Data API v3.")


cols = st.columns(2)
cols[0].metric('Subscribers',subs)
cols[1].metric('Videos',videos)
        
st.subheader('Daily routine as Data Scientist')
st.graphviz_chart(graph)

st.sidebar.caption('Wish to connect?')
st.sidebar.write('📧: mehulgupta2016154@gmail.com')

pdfFileObj = open('pdfs/mehul_gupta_resume.pdf', 'rb')
st.sidebar.download_button('download resume',pdfFileObj,file_name='mehul_gupta_resume.pdf',mime='pdf')



        

        
        
    
    
