# 최하영 · Software Engineer

육군 통신장교로 지휘통제체계를 운용했고, AWS 데이터센터에서 서버 장애에 대응했습니다. 지금은 LIG Defense & Aerospace에서 장비 데이터를 연결하는 소프트웨어를 개발하고 Kubernetes 기반 AI 서비스를 운영합니다.

**[웹 이력서](https://headfish96.github.io/Headfish96/resume/)**　·　[프로젝트 목록](https://headfish96.github.io/Headfish96/resume/#work)

## 멀티모달 데이터 송신기(MDS)

**개발 완료 · K-DEX 2026 시연**

실제 장비 없이 같은 시나리오를 반복할 수 있도록 장비별 송신 일정을 편집하는 타임라인을 만들었습니다. 영상은 RTSP로, 메타데이터는 HTTP로 보냅니다. 수신 순서가 달라져도 같은 장면을 찾을 수 있도록 영상과 메타데이터에 동일한 프레임 번호를 기록했습니다.

[설계와 구현](https://headfish96.github.io/Headfish96/v2/projects/mds.html)　·　[동기화 예제 실행](https://headfish96.github.io/Headfish96/examples/mds/)　·　[Python 코드와 테스트](docs/examples/mds/)

공개 예제는 가상의 프레임 네 개로 동기화 원리를 보여 줍니다. 실제 송신기 코드와 시험 자료는 포함하지 않았습니다.

## Kubernetes 모델 세트 전환 연구

한국통신학회 2026년도 하계종합학술발표회 제1저자 · 포스터 발표

임무 단계에 따라 필요한 모델을 한 세트로 전환하는 컨트롤러를 설계했습니다. 별도 Python 프로토타입에서는 nginx 모의 워크로드 5종을 사용해 두 배포 절차의 총 전환 시간을 각각 10회 측정했습니다.

| 모의 배포 절차 | 평균 총 전환 시간 |
| --- | ---: |
| 하나씩 배포하고 준비 상태를 순서대로 확인 | 6.08초 |
| 일괄 배포한 뒤 준비 상태를 병렬로 확인 | 0.99초 |

실험에서는 기존 세트를 먼저 내렸습니다. 논문에서 설계한 무중단 전환이나 실제 AI 모델의 추론 성능은 이 실험에서 측정하지 않았습니다.

[실험 설계](https://headfish96.github.io/Headfish96/v2/projects/model-transition.html)　·　[실험 코드와 원본 결과](https://github.com/Headfish96/tsdo-simulation)　·　[발표 논문](https://d2j16w31g89z0j.cloudfront.net/site/2026s/abs/0721-ZUPVY.pdf)

## 장비 연동과 온디바이스 AI

| 프로젝트 | 담당한 일 | 기술 및 코드 |
| --- | --- | --- |
| [실시간 제어 소프트웨어](https://headfish96.github.io/Headfish96/v2/projects/rtos.html) | 제어부 기능 개발, 운용부 연동, 장비 디버깅과 시험평가 | C · VxWorks |
| [RS-232 통신 모의기](https://headfish96.github.io/Headfish96/v2/projects/serial-simulator.html) | 화면과 송수신 처리를 분리하고 통신 기록 조회 기능 구현 | Python · PyQt · SQLite |
| [Linux 조이스틱 검증 도구](https://headfish96.github.io/Headfish96/v2/projects/flightstick.html) | 축별 입력값 정규화와 웹 화면 실시간 표시 | [Python · FastAPI · WebSocket](https://github.com/Headfish96/velocityone-flightstick-tester) |
| [피유](https://headfish96.github.io/Headfish96/v2/projects/piyou.html) | 손동작 인식과 iOS 출시 담당 · SSAFY 자율 프로젝트 전국 결선 1위 | Unity · MediaPipe · [팀 저장소](https://github.com/Headfish96/PiYou) |

## 경력

| 기간 | 소속 | 담당 업무 |
| --- | --- | --- |
| 2025.01 – 현재 | LIG Defense & Aerospace · C4I연구소 | 국방 소프트웨어 개발, 데이터 연동과 GPU 서버 운영 |
| 2024.07 – 2024.12 | AWS · Data Center Operations | 서버 장애 진단과 하드웨어 교체 |
| 2023.12 – 2024.05 | SSAFY 10기 실습코치 | 40여 팀의 프로젝트 지도와 발표 코칭 |
| 2020.03 – 2022.06 | 육군 통신장교 | 지휘통제체계 서버 운용과 복구 |
