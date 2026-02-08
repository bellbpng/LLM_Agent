from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()  # .env 파일에서 환경 변수 로드
api_key = os.getenv("OPENAI_API_KEY")  # 환경 변수에서 API 키 가져오기

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
    model="gpt-5", 
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "너는 언제까지의 최신 정보를 가지고 있어?"}
    ]
)

print(response)

print('----------------------------')
print(response.choices[0].message.content) # 출력된 응답에서 실제 메시지 내용만 추출하여 출력

