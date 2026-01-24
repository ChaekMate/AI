#!/usr/bin/env python3
import sys
from pathlib import Path

print("=== AI Curator 진단 ===\n")

# 1. 경로 확인
backend_root = Path.cwd()
project_root = backend_root.parent
ai_curator_path = project_root / "ai" / "curator"

print(f"1. 경로 확인:")
print(f"   Backend: {backend_root}")
print(f"   Project: {project_root}")
print(f"   AI Curator: {ai_curator_path}")
print(f"   존재 여부: {ai_curator_path.exists()}\n")

# 2. 파일 확인
if ai_curator_path.exists():
    print(f"2. 파일 확인:")
    print(f"   gemini_service.py: {(ai_curator_path / 'gemini_service.py').exists()}")
    print(f"   .env: {(ai_curator_path / '.env').exists()}\n")
    
    # 3. Import 테스트
    sys.path.insert(0, str(ai_curator_path))
    try:
        from gemini_service import CuratorAIService
        print(f"3. Import: ✅ 성공\n")
        
        # 4. .env 확인
        import os
        api_key = os.getenv('GOOGLE_API_KEY')
        print(f"4. API Key: {'✅ 있음' if api_key else '❌ 없음'}\n")
        
        # 5. AI 테스트
        service = CuratorAIService()
        print(f"5. AI 서비스: {'✅ 활성화' if service.enabled else '⚠️ 비활성화 (폴백 모드)'}\n")
        
    except Exception as e:
        print(f"3. Import: ❌ 실패")
        print(f"   에러: {e}\n")
        import traceback
        traceback.print_exc()
else:
    print("❌ AI Curator 경로를 찾을 수 없습니다!")
