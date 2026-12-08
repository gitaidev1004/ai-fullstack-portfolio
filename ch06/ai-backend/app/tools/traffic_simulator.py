"""교통 데이터 모의 생성기

실제 센서 대신 사용한다. 평일 출퇴근 시간대에 속도가 떨어지도록
만들어, 화면에서 의미 있는 변화를 볼 수 있게 한다.

실행: python app/tools/traffic_simulator.py
"""
import random
import time
from datetime import datetime

import requests

BACKEND = "http://localhost:8080/api/traffic/collect"
TOKEN = "여기에 로그인 토큰을 넣으세요"
SPOTS = [1, 2, 3]
INTERVAL = 5          # 초


def base_speed(hour: int) -> int:
    """시간대별 기준 속도"""
    if 7 <= hour <= 9 or 18 <= hour <= 20:
        return 28          # 출퇴근 시간
    if 0 <= hour <= 5:
        return 78          # 심야
    return 55              # 평시


def main():
    print("교통 데이터 생성 시작 ({}초 간격, Ctrl+C로 중지)"
          .format(INTERVAL))
    sent = 0

    try:
        while True:
            hour = datetime.now().hour
            for spot_id in SPOTS:
                speed = max(5, int(random.gauss(base_speed(hour), 9)))
                vehicles = random.randint(20, 160)

                try:
                    response = requests.post(
                        BACKEND,
                        json={"spotId": spot_id, "speed": speed,
                              "vehicles": vehicles},
                        headers={"Authorization": "Bearer " + TOKEN},
                        timeout=5)
                    sent += 1
                    result = response.json()
                    mark = "" if result.get("alert") == "NONE" \
                        else "  <-- " + result["alert"]
                    print("  지점 {} 속도 {}km/h{}".format(
                        spot_id, speed, mark))
                except requests.RequestException as exc:
                    print("  전송 실패:", exc)

            time.sleep(INTERVAL)

    except KeyboardInterrupt:
        print("\n총 {}건을 전송했습니다.".format(sent))


if __name__ == "__main__":
    main()
