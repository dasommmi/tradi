from src.infrastructure.kis.auth import get_access_token


def main():
    access_token = get_access_token()

    print("KIS API 연결 성공!")
    print(access_token)


if __name__ == "__main__":
    main()
