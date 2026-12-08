"""개발 환경 통합 점검 스크립트

실행: python check_env.py
각 구성 요소의 접속 가능 여부와 버전을 확인한다.
"""
import socket
import subprocess
import sys
import time

CHECKS_PORT = [
    ("PostgreSQL", "localhost", 5432),
    ("Redis", "localhost", 6379),
]

CHECKS_CMD = [
    ("Python", [sys.executable, "--version"]),
    ("Java", ["java", "-version"]),
    ("Node.js", ["node", "--version"]),
    ("Docker", ["docker", "--version"]),
    ("Git", ["git", "--version"]),
]


def check_port(host, port, timeout=1.5):
    """포트가 열려 있는지 확인하고 응답 시간을 돌려준다"""
    started = time.time()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True, int((time.time() - started) * 1000)
    except OSError:
        return False, 0


def check_command(args):
    """명령을 실행해 버전 문자열을 얻는다"""
    try:
        result = subprocess.run(args, capture_output=True, text=True,
                                timeout=10)
        output = (result.stdout or result.stderr).strip()
        return True, output.splitlines()[0] if output else ""
    except (OSError, subprocess.SubprocessError):
        return False, ""


def main():
    print("=" * 58)
    print(" 개발 환경 통합 점검")
    print("=" * 58)

    passed = 0
    total = len(CHECKS_CMD) + len(CHECKS_PORT)

    print("\n[1] 설치된 도구")
    for name, args in CHECKS_CMD:
        ok, version = check_command(args)
        mark = "OK  " if ok else "FAIL"
        print("  {} {:10s} {}".format(mark, name, version))
        passed += 1 if ok else 0

    print("\n[2] 서비스 접속")
    for name, host, port in CHECKS_PORT:
        ok, elapsed = check_port(host, port)
        mark = "OK  " if ok else "FAIL"
        detail = "{}ms".format(elapsed) if ok else "접속 불가"
        print("  {} {:10s} {}:{} ({})".format(mark, name, host, port, detail))
        passed += 1 if ok else 0

    print("\n" + "-" * 58)
    print(" 결과: {}/{} 항목 통과".format(passed, total))
    if passed == total:
        print(" 모든 준비가 끝났습니다. 2장으로 넘어가십시오.")
    else:
        print(" 실패한 항목을 1.2~1.4절에서 다시 확인하십시오.")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
