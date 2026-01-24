from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
print(f"API Key: {api_key[:10] if api_key else 'None'}...")

try:
    client = genai.Client(api_key=api_key)
    
    print("\n✅ 사용 가능한 모델 목록:")
    for model in client.models.list():
        print(f"  - {model.name}")
        if hasattr(model, 'supported_generation_methods'):
            print(f"    지원 메서드: {model.supported_generation_methods}")
    
    # 간단한 테스트
    print("\n🧪 테스트 생성 중...")
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents='안녕하세요, 간단한 인사말을 해주세요.'
    )
    print(f"✅ 응답: {response.text}")
    
except Exception as e:
    print(f"❌ 에러: {type(e).__name__}: {e}")