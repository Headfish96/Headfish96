"""Public-facing v2 project narratives, independent of the retained v1 pages."""
import re
from html import escape


def section(title, body, id=None):
    anchor=f' id="{id}"' if id else ''
    return f'<section class="case-section"{anchor}><h2>{escape(title)}</h2><p>{escape(body)}</p></section>'


def mds_content():
    sections=[
        ('프로젝트 소개','MDS는 영상·음성·이미지·메시지를 하나의 시간표로 편집하고 수신 시스템에 보내는 프로그램입니다. 반복되는 연동 시험을 같은 조건으로 실행하고, 송신한 데이터와 수신 결과를 함께 살펴볼 수 있도록 만들었습니다. 요구 정의부터 화면, Python 실행 엔진, 미디어 파이프라인, 검증 도구까지 ChatGPT·Codex와 협업하며 개발했습니다.','overview'),
        ('시간축으로 편집하는 시나리오','브라우저에서 자산과 송신 주체·채널을 등록하고, 트랙 위에 항목을 추가하거나 이동합니다. 영상 구간, 음성, 이미지와 반복 메시지를 한 시간축에서 구성하며 파일·목적지 누락, 구간 겹침과 경로 충돌을 실행 전에 검사합니다. 시나리오·자산·전문 형식·실행 이력을 작업공간에 저장합니다.','workflow'),
        ('화면과 실제 송신 엔진의 분리','브라우저는 편집과 제어·상태 표시를 담당하고 operator_ui.py가 HTTP API를 제공합니다. 실제 실행은 core/operator_runtime.py의 OperatorRuntime이 맡습니다. 실행을 시작할 때 시나리오를 복사해 이후 편집한 값이 진행 중인 송신에 섞이지 않도록 했습니다. 서버에서 실행 시각과 작업별 시작·종료를 관리합니다.','architecture'),
        ('영상과 메타데이터를 같은 프레임으로 맞추기','GStreamer의 미디어 시각에 맞춰 영상은 RTSP로 MediaMTX에 보내고, 프레임별 JSON은 HTTP 작업 큐로 Relay에 보냅니다. H.264 SEI와 JSON에 같은 frameIndex를 연결해 영상 프레임과 부가 데이터를 대조합니다. 수신부는 도착 순서가 달라도 프레임 번호와 재생 시각으로 같은 장면을 찾습니다.','synchronization'),
        ('여러 클립을 하나의 송출 세션으로 연결','video_sequence.py와 independent_streams.py가 여러 영상 구간과 전체 메타데이터를 공통 시간축으로 준비합니다. 같은 채널의 연속 클립은 하나의 인코더와 RTSP publisher를 공유하도록 구성했습니다. 카메라 OFF 구간에는 영상 가용 상태를 별도로 표시하며 메타데이터 흐름을 유지합니다.',None),
        ('송신 경로를 데이터 성격에 맞게 구성','영상·음성 스트림은 RTSP로, 메타데이터·메시지·이미지 업로드는 HTTP로 분리했습니다. relay_publisher.py는 크기가 제한된 대기열과 병렬 작업자로 요청을 처리하고 연결 재사용, 지연, 실패를 기록합니다. MDS는 Relay에 HTTP로 요청하며 RabbitMQ에 직접 발행하지 않습니다.',None),
        ('사전 점검부터 실행 보고서까지','실행 계획을 만든 뒤 파일·시간·입력 형식·목적지와 수신 준비 상태를 점검합니다. 준비, 실행, 잔여 작업 처리와 결과 집계를 상태로 관리하고 RTSP 되읽기, Relay 응답, 수신 프레임 대조와 실행 로그를 보고서로 모읍니다. 화면 미리보기와 실제 전송, 수신 관측을 단계별로 보여주도록 설계했습니다.','execution'),
        ('반복 송신과 동기화 검증','미디어 재생 시각과 메타데이터의 일치, 클립 경계의 중복 송신, 반복 일정의 종료 경계, 실행 중 편집값의 혼입을 주요 문제로 다뤘습니다. Python 회귀 테스트와 JavaScript 편집·실행 테스트를 구성하고, 실행 보고서와 프레임 비교 화면을 통해 수정 결과를 확인했습니다.',None)
    ]
    nav='<nav class="case-nav" aria-label="프로젝트 목차"><a href="#overview">프로젝트 소개</a><a href="#workflow">시나리오 편집</a><a href="#architecture">실행 구조</a><a href="#synchronization">미디어 동기화</a><a href="#execution">실행과 결과</a></nav>'
    figure='<figure class="case-figure mds-interface"><a href="../assets/mds-timeline.webp" target="_blank" rel="noopener"><img src="../assets/mds-timeline.webp" alt="MDS의 실제 시나리오 편집 화면. 송신 주체별 트랙과 시간축에 데이터 일정을 배치합니다." loading="lazy"></a><figcaption>MDS 시나리오 편집 화면 · 클릭하면 원본 보기</figcaption></figure>'
    return nav+figure+'<div class="case-content"><div>'+''.join(section(t,b,i) for t,b,i in sections)+'</div><aside class="case-aside"><div class="case-outcome"><h2>담당 역할</h2><p>개인 프로젝트 · 기획·설계·개발<br>Python 실행 엔진 · 브라우저 편집 UI<br>GStreamer 미디어 처리 · 통합 검증</p></div><p class="aside-label">TECHNOLOGY</p><ul class="tags"><li>Python</li><li>GStreamer</li><li>FFmpeg</li><li>JavaScript</li><li>RTSP</li><li>HTTP</li><li>Docker</li></ul></aside></div>'


def unity_content():
    items=[
        ('Unity에서 동작하는 온디바이스 비전 인식','Unity 2022.3.11f1과 MediaPipe Unity Plugin 0.12.0을 사용합니다. 카메라 영상에서 얼굴과 양손의 랜드마크를 얻고, C# 스크립트가 인식 결과를 식사·양치 상태로 바꿉니다. 이 상태를 캐릭터 반응·진행도·안내 UI에 연결해 아이가 직접 참여하는 경험을 구성했습니다.','unity-vision'),
        ('식사 동작 판정','EatingDataHandler는 양손 엄지와 입술 랜드마크의 좌표를 읽고 두 점의 거리로 손이 입 주변에 있는지 판단합니다. ARScoreManager가 식사 여부와 얼굴이 화면을 벗어난 상태를 받아 점수·시청자 수·위치 안내 흐름에 연결합니다.','unity-eating'),
        ('Convex Hull을 활용한 손 모양 판정','TeethPosDataHandler는 손의 랜드마크를 2차원 점 집합으로 바꿔 Convex Hull을 구합니다. 손목·손가락의 지정 지점이 볼록 껍질에 포함되는지 살펴 손을 편 상태와 쥔 상태를 구분하고, 입 주변에 있는 손의 위치 조건과 결합해 양치 동작을 판정합니다.','unity-brushing'),
        ('장면과 게임 상태의 연결','식사와 양치에 각각 튜토리얼·인식·결과 장면을 구성했습니다. 식사 장면은 얼굴·손 인식과 점수 갱신을, 양치 장면은 동작 상태·진행도·랜드마크 등장·캐릭터 애니메이션을 연결합니다. 주요 장면은 EditorBuildSettings에서 빌드 대상으로 관리합니다.',None),
        ('Unity · Plastic SCM 협업','Unity 프로젝트는 Plastic SCM으로 관리한 원본 워크스페이스를 바탕으로 확인했습니다. /main 브랜치와 changeset 1316의 메타데이터, C# 스크립트와 장면 구성이 남아 있습니다. 서버와 앱의 작업을 나누어 진행하고 기획·발표·백엔드·AI 적용을 함께 맡았습니다.',None)
    ]
    return '<div class="unity-implementation">'+''.join(section(t,b,i) for t,b,i in items)+'</div>'


def refine_case(id, src):
    # Keep the portfolio focused on the work; remove editorial audit notes.
    src=re.sub(r'<section class="case-section" id="review">.*?</section>','',src,flags=re.S)
    src=re.sub(r'<a href="#review">.*?</a>','',src,flags=re.S)
    src=re.sub(r'<p class="(?:scope|source-version|tradeoff)">.*?</p>','',src,flags=re.S)
    src=re.sub(r'<div class="wrap brand-credits">.*?</div>','',src,flags=re.S)
    src=src.replace('Headfish96<span class="brand-dot">.</span>','최하영')
    src=src.replace(' · Headfish96',' · 최하영').replace('Headfish96 · Software Engineer','최하영 · Software Engineer')
    if id=='mds':
        src=re.sub(r'<nav class="case-nav".*?(?=<nav class="case-next")',mds_content(),src,flags=re.S)
        src=re.sub(r'<ul class="tags" aria-label="사용 기술">.*?</ul>','<ul class="tags" aria-label="사용 기술"><li>Python</li><li>GStreamer</li><li>FFmpeg</li><li>JavaScript</li><li>RTSP</li><li>HTTP</li></ul>',src,count=1,flags=re.S)
    if id=='piyou':
        src=re.sub(r'<section class="case-section"><h2>(?:해결할 문제|본인 역할|AI 적용|백엔드 처리)</h2>.*?</section>','',src,flags=re.S)
        src=src.replace('<nav class="case-nav"','<nav class="case-nav"',1)
        src=src.replace('<a href="#architecture">구조도</a>','<a href="#unity-vision">온디바이스 비전</a><a href="#architecture">백엔드 구조</a>')
        src=src.replace('<section class="architecture-section"',unity_content()+'<section class="architecture-section"',1)
        src=src.replace('팀 프로젝트의 공개 코드에서 확인한 핵심 구성입니다. 개인 담당 역할은 위에 따로 표시했습니다.','아이·수집 데이터 관리, 예약 작업과 알림 발송을 연결한 백엔드 구성입니다.')
    if id in {'rtos','serial-simulator','mds','model-transition','flightstick','piyou'}:
        src=src.replace('href="../../developer-v2.html#projects">Projects 목록으로 돌아가기','href="../../resume/#work">웹 이력서의 프로젝트 목록으로 돌아가기')
        src=src.replace('href="../../developer-v2.html">개발자 포트폴리오','href="../../resume/">웹 이력서')
        src=src.replace('class="brand" href="../../developer-v2.html"','class="brand" href="../../resume/"')
    if id=='mds' and '../../examples/mds/' not in src:
        src=src.replace('</header><dl class="case-meta">','<div class="case-links"><a href="../../examples/mds/">가상 데이터로 동기화 실험하기 ↗</a><a href="https://github.com/Headfish96/Headfish96/tree/main/docs/examples/mds">Python 예제 코드와 테스트 ↗</a></div></header><dl class="case-meta">',1)
    return src
