# 출처: docs/code-snippets/34-api-or-extension.py
# 34차시. API 또는 선택 확장 기능 추가 — 대시보드 QR 코드 생성
# 보드/환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 부품/파일: 우리 팀 대시보드 URL, 출력 파일 dashboard_qr.png
# 포트/입력: (이 코드는 하드웨어를 직접 읽지 않습니다)
#
# 메이커 페어 부스 앞에 붙일 QR 코드 한 장을 만든다.
# 사전에 한 번만 설치: pip install qrcode[pil]

import qrcode

# 우리 팀이 33차시 README에 적어 둔 대시보드 주소를 그대로 옮긴다
DASHBOARD_URL = "https://share.streamlit.io/our-team/classroom-dashboard"
TEAM = "A1"
OUTPUT_PATH = "dashboard_qr.png"


def make_qr(url, path):
    """주어진 URL을 담은 QR 이미지를 path 위치에 저장한다."""
    qr = qrcode.QRCode(
        version=None,                # 데이터 길이에 맞춰 자동 결정
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,                 # 한 칸의 픽셀 크기
        border=4,                    # 바깥 여백 (칸 수)
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(path)
    return path


if __name__ == "__main__":
    saved = make_qr(DASHBOARD_URL, OUTPUT_PATH)
    print(f"team={TEAM} | url={DASHBOARD_URL}")
    print(f"QR 저장 완료: {saved}")
    print("이 이미지를 인쇄해 부스 앞에 붙입니다.")
