import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st

# 1. .env 파일의 환경 변수를 읽어옵니다.
load_dotenv()

# 2. 시스템 환경 변수에서 키를 가져옵니다.
# 랭체인의 ChatGoogleGenerativeAI는 'GOOGLE_API_KEY'라는 이름의 
# 환경 변수가 있으면 자동으로 인식하므로, 아래처럼만 써도 작동합니다.
llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash")

# 테스트
# response = llm.invoke("환경 변수 설정이 완료되었습니다. 인사를 건네주세요.")
# print(response.content)

# response2 = llm.invoke("내가 먹을 것은 ")
# print(response2.content)

st.title("LangChain Google Gemini-2.0-flash with Streamlit")
st.write("This is a simple app using LangChain with Google Gemini-2.0-flash model.")

st.title("인공지능 시인")
title = st.text_input("시의 주제를 제시해주세요.:")

if st.button("시 생성하기"):
    with st.spinner("시 생성 중..."):
        result = llm.invoke(title+"에 대한 시를 지어주세요.")
        st.write(result.content) 
else:
    st.write("시 생성 버튼을 눌러주세요.")


