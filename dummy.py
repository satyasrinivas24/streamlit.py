import streamlit as st
import requests
st.title("Welcome to Hotel")
st.header("Rooms | Cafe | Food")
st.subheader("Hotel will open  11.30 Am to 11.30 Pm")
st.text("This is my Hotel...")
st.image("https://www.cvent.com/sites/default/files/styles/focus_scale_and_crop_800x450/public/image/2021-01/iStock-537361842-2.jpg.webp?itok=3AP5sJNm")
st.text("This is my Hotel Rooms......")
st.image("https://cdn.pixabay.com/photo/2020/10/18/09/16/bedroom-5664221_1280.jpg")
st.text("This is the menu of food items")
st.image("https://cdn.dribbble.com/userupload/31556886/file/original-1b227b366647139e3d1574ed65824897.png?resize=1600x1252&vertical=center")
st.audio_input("speak")
st.balloons()
st.selectbox("Rooms",["single Bedroom","Double Bedroom"])
st.radio("select one",['single','couples'])
st.title("welcome to the college")

#=======================================================================================================================================================================================

# st.title("Finding Rhyming word")
# word = st.text_input("Enter the word",placeholder="rat")
# is_clicked = st.button("conitnue",type="primary")
# if is_clicked:
#     endpoint =f"https://api.datamuse.com/words?sp={word}"
#     response = requests.get(endpoint)
#     data = response.json()
#     if response.status_code == 200:
#         for item in data:
#             st.write(item.get('word'))
#         else:
#             st.toast("Something went wrong")


# import streamlit as st
# import requests

# first = st.text_input()
# second = st.text_input()
# url = "http://127.0.0.1:8000/add?first={first}&second={second}"
# res = requests.get(url)
# res=res.json()
# st.write(res.get('result'))
