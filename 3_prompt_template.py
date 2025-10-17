# 3) 프롬프트 템플릿화 (함수로 래핑)
import ollama
import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv
import sys

def ask(model, task, system="한국어로 간결하고 정확하게 답해줘.", **options):
    return ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": task}
        ],
        options=options or {}
    )['message']['content']


print(ask('gemma3:1b', "대한민국을을 한 문장으로 설명해줘."))



# .env 파일에서 환경 변수를 로드합니다.
load_dotenv()

# 환경 변수에서 Slack Bot Token을 불러옵니다.
slack_token = os.getenv("SLACK_BOT_TOKEN")

if not slack_token:
    print("오류: .env 파일에 SLACK_BOT_TOKEN이 설정되지 않았습니다.")
    print("토큰을 얻은 후, .env 파일을 생성하고 SLACK_BOT_TOKEN='xoxb-...' 형태로 저장하세요.")
    sys.exit(1)

# WebClient 인스턴스 생성
client = WebClient(token=slack_token)

# 2. 메시지를 보낼 채널 ID 또는 채널 이름을 입력합니다.
# 주의: 봇이 이 채널에 초대되어 있어야 합니다.
channel_id = "C09K44AQUGP"

# 3. 보낼 메시지 내용을 입력합니다.
message_text = "안녕하세요! Slack API를 통해 보내는 테스트 메시지입니다. [by jslee82]"

try:
    # chat_postMessage API 호출
    response = client.chat_postMessage(
        channel=channel_id,
        text="[20232498]조민주" + ask('gemma3:1b', "대한민국을을 한 문장으로 설명해줘.")
    )
    print("메시지가 성공적으로 전송되었습니다.")
    print(f"전송된 채널: {channel_id}")
    
except SlackApiError as e:
    # API 호출 실패 시 에러 코드를 확인합니다.
    print(f"메시지 전송에 실패했습니다: {e.response['error']}")
    print("오류 원인: 토큰이 유효하지 않거나, 봇이 채널에 초대되어 있지 않을 수 있습니다.")
    sys.exit(1)
