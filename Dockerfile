# 1. 베이스 이미지 선택 (파이썬 3.10 버전 사용)
FROM python:3.10-slim

# 2. 작업 디렉토리 설정 (컨테이너 내부의 /app 폴더)
WORKDIR /app

# 3. 필요한 파일 복사
# (현 폴더의 모든 파일을 컨테이너 안의 /app 폴더로 복사)
COPY . .

# 4. Flask 라이브러리 설치
RUN pip install Flask

# 5. 환경 변수 설정 (Flask가 app.py를 찾도록)
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0

# 6. 컨테이너가 시작될 때 실행할 명령
CMD ["flask", "run", "--port=8080"]