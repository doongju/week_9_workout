from flask import Flask, render_template, jsonify, abort
import json
import os # 파일 경로를 다루기 위해 os 모듈을 가져옵니다.

# 1. Flask 앱을 생성합니다.
# static_folder='static'은 CSS, JS 파일들을 'static' 폴더에서 찾는다는 설정입니다.
# templates_folder='templates'는 HTML 파일들을 'templates' 폴더에서 찾는다는 설정입니다.
app = Flask(__name__, static_folder='static', template_folder='templates')

# --- 2. 데이터 로드 헬퍼 함수 ---
def load_data(page_name):
    """
    'data/' 폴더에서 <page_name>.json 파일을 읽어옵니다.
    파일이 없거나 JSON 형식이 잘못된 경우 에러를 처리합니다.
    """
    # os.path.join을 사용해 data/subject.json 같은 파일 경로를 만듭니다.
    file_path = os.path.join('data', f'{page_name}.json')
    
    try:
        # 'utf-8' 인코딩으로 파일을 엽니다. (한글 깨짐 방지)
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        # 해당 이름의 .json 파일이 'data/' 폴더에 없으면 404 에러를 반환합니다.
        print(f"에러: {file_path} 파일을 찾을 수 없습니다.")
        abort(404, description=f"데이터 파일 '{page_name}.json'을(를) 찾을 수 없습니다.")
    except json.JSONDecodeError:
        # 파일은 있으나, JSON 문법이 틀렸을 경우 500 에러를 반환합니다.
        print(f"에러: {file_path} 파일의 JSON 형식이 잘못되었습니다.")
        abort(500, description=f"데이터 파일 '{page_name}.json'의 형식이 올바르지 않습니다.")

# --- 3. HTML 페이지 서빙 (총 6개) ---
# 사용자가 브라우저에서 접속하는 주소 (예: http://localhost:5000/subject)

@app.route('/')
def main_page():
    # '/' (메인) 경로로 접속하면 'templates/' 폴더에서 'main.html'을 찾아 보여줍니다.
    return render_template('main.html')

@app.route('/subject')
def subject_page():
    return render_template('subject.html')

@app.route('/rationale')
def rationale_page():
    return render_template('rationale.html')

@app.route('/features')
def features_page():
    return render_template('features.html')

@app.route('/environment')
def environment_page():
    return render_template('environment.html')

@app.route('/team')
def team_page():
    return render_template('team.html')

# --- 4. JSON API 서빙 (총 6개) ---
# 요구사항 4번: /api/<페이지명> (예: http://localhost:5000/api/subject)

@app.route('/api/main')
def main_api():
    data = load_data('main') # data/main.json 파일 내용을 반환
    return jsonify(data)

@app.route('/api/subject')
def subject_api():
    data = load_data('subject') # data/subject.json
    return jsonify(data)

@app.route('/api/rationale')
def rationale_api():
    data = load_data('rationale') # data/rationale.json
    return jsonify(data)

@app.route('/api/features')
def features_api():
    data = load_data('features') # data/features.json
    return jsonify(data)

@app.route('/api/environment')
def environment_api():
    data = load_data('environment') # data/environment.json
    return jsonify(data)

@app.route('/api/team')
def team_api():
    data = load_data('team') # data/team.json
    return jsonify(data)

# --- 5. 서버 실행 ---
# 'if __name__ == "__main__":' 블록은
# 'python app.py'로 직접 실행했을 때만 서버가 작동하도록 합니다.
# (Docker는 이 부분을 사용하지 않고 'CMD' 명령어로 직접 flask를 실행합니다.)
if __name__ == '__main__':
    # host='0.0.0.0'은 모든 IP에서의 접속을 허용합니다 (Docker 실행 시 필수)
    # port=5000은 5000번 포트를 사용합니다.
    # debug=True는 코드가 바뀔 때마다 서버를 자동으로 재시작해주는 개발용 옵션입니다.
    app.run(host='0.0.0.0', port=80, debug=True)