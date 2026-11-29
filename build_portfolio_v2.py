"""Build the separate v2 portfolio without changing v1 pages."""
from pathlib import Path
import json,re,html
ROOT=Path(__file__).parent
D=ROOT/'docs'; V=D/'v2'; (V/'projects').mkdir(parents=True,exist_ok=True)
projects={p['id']:p for p in json.loads((ROOT/'portfolio-content.json').read_text())['projects']}
order=['rtos','serial-simulator','mds','model-transition','piyou','billage','codehive','flightstick']
titles={'rtos':'RTOS / VxWorks','mds':'MDS','model-transition':'Kubernetes 모델 세트 전환 연구','flightstick':'Flightstick Tester'}
for i,p in projects.items(): p['display']=titles.get(i,p['title'])
projects['rtos']['tags']=['C','VxWorks','RTOS','시험평가']
projects['mds']['role']='요구 정의 · Python/GStreamer 개발 · 동기화·중복 전송 검증'
projects['mds']['tags']=['Python','GStreamer','미디어 송신','AI 협업']
projects['model-transition']['role']='제1저자 · 모델 세트 전환 설계 · 프로토타입·비교 실험'
projects['model-transition']['status']='한국통신학회 2026 하계종합학술발표회'
projects['piyou']['category']='On-device AI / Computer Vision'
projects['piyou']['subtitle']='기기에서 식사·양치 동작을 인식하는 아동 생활습관 서비스'
tech={
 'rtos':[('vxworks.svg','VxWorks','실시간 제어')],
 'serial-simulator':[('python.svg','Python','직렬 통신 모의')],
 'mds':[('gstreamer.svg','GStreamer','미디어·메타데이터 동기화')],
 'model-transition':[('kubernetes.svg','Kubernetes','AI 모델 세트 전환')],
 'piyou':[('mediapipe.svg','MediaPipe','온디바이스 AI · 비전 인식'),('unity.png','Unity','구현 엔진')],
 'billage':[('spring.svg','Spring','모의 금융 API')],
 'codehive':[('spring.svg','Spring','실시간 공동 편집 · 코드 실행')],
 'flightstick':[('python.svg','Python','장치 입력 · 실시간 시각화')]
}
def tech_markup(id,prefix):
 return '<div class="project-technologies" aria-label="대표 기술">'+''.join(f'<span class="technology"><img class="technology-logo {name.lower()}" src="{prefix}assets/tech/{file}" alt="{name} 로고"><span>{label}</span></span>' for file,name,label in tech[id])+'</div>'


extras={
'rtos':[('C · VxWorks 개발과 디버깅','C로 제어 소프트웨어를 개발·유지보수하고 장비 시험평가에 참여했습니다. 실행 중 반복되던 메모리 충돌을 추적해 관련 태스크를 찾아 수정했습니다.'),('장비 통신 개선','데이터 증가 이후 반복된 RS232 통신 문제를 확인하고 통신 속도를 조정해 시험했습니다. 정상 동작을 확인한 뒤 고객사와 협의해 적용했습니다. 별도로 네트워크 전송 신뢰성을 높이기 위해 UDP를 TCP로 변경했습니다.')],
'mds':[('반복 가능한 시험 입력','미래 지휘통제 플랫폼에 같은 조건으로 시험 데이터를 반복 입력하기 위해 Python·GStreamer 기반 멀티미디어 스트리밍·송신 도구를 개발하고 있습니다.'),('영상과 부가 데이터의 시각 맞추기','영상·음성·이미지의 송신 일정을 편집하고 영상을 실시간으로 스트리밍합니다. 영상과 별도로 보내는 부가 데이터가 같은 장면을 가리키도록 프레임 재생 시각을 맞췄습니다. 클립 경계에서 중복 전송이 발생하는지 자동 테스트로 검사했습니다.')],
'model-transition':[('연구 배경과 역할','함께 작동해야 하는 AI 모델을 하나씩 교체하면 일부만 새 구성으로 바뀐 상태가 생깁니다. 필요한 모델을 한 묶음으로 전환하는 컨트롤러를 설계했습니다. 한국통신학회 2026년 하계종합학술발표회 제1저자로 연구를 발표했습니다.'),('모의 환경 비교 결과','순차 전환과 일괄 전환을 각 10회 측정했습니다. 전체 모델 준비 시간은 평균 6.08초에서 0.99초로 줄었습니다. 모의 Deployment 비교 결과이며 실제 AI 모델의 추론 성능이나 운영 서비스 성능을 뜻하지 않습니다.')],
'piyou':[('프로젝트 개요 · 2023.10.10–11.30','SSAFY 9기 자율 프로젝트로 진행한 6인 팀 서비스입니다. 영상만 보며 식사하거나 양치를 미루는 아이들이 직접 참여하도록 미러링·동작 인식·게임을 결합했습니다. 아동·부모·유치원 교사·아동 전문가의 자문을 기획에 반영했습니다.'),('온디바이스 AI · 비전 인식','MediaPipe를 Unity에 적용해 카메라로 들어오는 얼굴·손의 움직임을 기기 안에서 인식하고 게임 상호작용에 연결했습니다. 손동작 인식 보완에는 Convex Hull을 적용했습니다. Unity는 앱과 게임을 구현한 엔진이며, 핵심은 비전 인식 결과를 식사·양치 행동 피드백에 연결하는 것입니다.'),('사용자 경험과 주요 기능','식사 중 모션에 반응하는 캐릭터와 식사 속도 안내, 양치 진행에 따라 바뀌는 세계여행 화면, 모바일·워치 알림을 제공합니다. 캐릭터·모자·배경 수집으로 반복 사용을 유도했습니다.'),('팀에서 맡은 일과 결과','팀장으로 기획·발표를 맡고 백엔드·AI 적용에 참여했습니다. MediaPipe를 Unity에 적용하고 손동작 인식 보완에 Convex Hull을 사용했습니다. SSAFY 자율 프로젝트 전국 1등은 6인 팀이 함께 받은 상입니다.')],
'billage':[('프로젝트 개요 · 2023.08.21–10.06','지인 사이의 돈 거래에서 약속과 거래 내역을 남기기 위한 6인 팀 서비스입니다. 차용증 작성, 계좌 조회, 거래 기록과 상환 알림을 한 흐름으로 구성했습니다. 팀장으로 기획·발표·백엔드·인프라를 담당했습니다.'),('계좌 조회에서 계약 관리까지','본인 확인과 간편 비밀번호 설정 후 모의 은행 계좌를 조회하고 주계좌를 등록합니다. 차용증과 거래 내역을 관리하는 서비스와 금융 정보를 제공하는 모의 서비스를 구분했습니다.'),('금융 연동을 모의 서비스로 구성','실제 금융기관 운영 API 대신 은행·MyData·Openbanking 역할의 모의 API와 DB를 구축했습니다. 은행 서비스 일부는 Gateway·Eureka로 분리하고 WebClient로 연동했습니다. 공개 코드에서 비활성화된 이체 호출은 완료 기능과 구분해 아래에서 설명합니다.')],
'codehive':[('프로젝트 개요 · 2023.07.10–08.18','SSAFY 9기 공통 프로젝트로 6주간 진행한 6인 팀 서비스입니다. 코드를 별도 사이트에서 실행하고 결과를 대화방에 다시 공유하던 알고리즘 스터디 흐름을 한 플랫폼으로 모았습니다. 기획·발표·백엔드를 담당했습니다.'),('스터디 준비부터 함께 풀기까지','스터디 생성·초대·일정 관리와 자료 업로드를 지원합니다. 진행 중에는 문서·코드를 공동 편집하고 음성통화·채팅으로 소통하며 실행 결과를 공유합니다. 공동 편집과 코드 실행·결과 전달의 경로를 나누어 구성했습니다.'),('팀 성과','SSAFY 9기 공통 프로젝트 우수상을 팀으로 수상했습니다. 아래는 팀 서비스의 공개 코드에서 확인한 구성과 동작이며, 전체 기능을 개인 단독 구현으로 소개하지 않습니다.')]
}

def esc(s):return html.escape(s)
def section_content(items):return ''.join(f'<section class="case-section"><h2>{esc(t)}</h2><p>{esc(b)}</p></section>' for t,b in items)
for id in order:
 p=projects[id]; src=(D/'projects'/f'{id}.html').read_text()
 src=src.replace('../developer.html','../../developer-v2.html').replace('../index.html','../../index.html').replace('../assets/','../../assets/').replace('../portfolio.css','../../portfolio.css').replace('../portfolio.js','../../portfolio.js')
 src=src.replace('</head>','<link rel="stylesheet" href="../portfolio-v2.css"></head>')
 src=src.replace('https://headfish96.github.io/Headfish96/projects/','https://headfish96.github.io/Headfish96/v2/projects/')
 src=src.replace('#archive','#projects')
 if id=='piyou':
  src=src.replace('식사·양치 활동에 게임과 동작 인식을 결합한 아동 생활습관 개선 서비스입니다.', 'MediaPipe 기반 온디바이스 AI로 얼굴·손의 움직임을 인식하고 식사·양치 게임에 연결한 아동 생활습관 개선 서비스입니다.')
 if id=='mds':
  src=src.replace('요구사항 구체화 · AI 구현 결과 확인 · 오류·사용 흐름 개선',projects[id]['role'])
 if id=='model-transition':
  src=src.replace('모델 세트 전환 아키텍처 공동 연구 · 프로토타입·실험 결과 정리',projects[id]['role'])
 src=re.sub(r'<a[^>]*href="https://coder-angrybird.tistory.com/"[^>]*>.*?</a>','',src)
 intro=section_content(extras.get(id,[]))
 image=f'<figure class="v2-detail-cover"><img src="../assets/{id}-cutout.webp" alt="{esc(p["display"])} 프로젝트 콘셉트 일러스트"><figcaption>프로젝트의 핵심 기술을 표현한 일러스트</figcaption></figure>'+tech_markup(id,'../')
 if '<nav class="case-nav"' in src:
  src=src.replace('<nav class="case-nav"',image+intro+'<nav class="case-nav"',1)
 else:
  src=src.replace('<div class="case-content">',image+intro+'<div class="case-content">',1)
 # Only navigate within curated v2 projects.
 src=re.sub(r'<nav class="case-next".*?</nav>',f'<nav class="case-next"><a href="../../developer-v2.html#projects">Projects 목록으로 돌아가기</a></nav>',src,flags=re.S)
 if id=='piyou':
  src=src.replace('</footer>','<div class="wrap brand-credits"><p>This website is not sponsored by or affiliated with Unity Technologies or its affiliates. Unity and the Unity logo are trademarks or registered trademarks of Unity Technologies or its affiliates in the U.S. and elsewhere. <a href="https://unity.com/legal/branding-trademarks">Unity logo attribution</a></p></div></footer>')
 (V/'projects'/f'{id}.html').write_text(src)

career=[
('2025 — 현재','LIG Defense & Aerospace','C4I연구소','C/VxWorks 개발·시험평가, 장비 연동 도구와 AI 플랫폼 개발',[
('개발 · 시험평가','C/VxWorks 제어 SW 개발·유지보수와 장비 시험평가. 메모리 충돌 추적 및 태스크 수정, 장비 통신 문제 분석과 고객사 협의 후 설정 개선.'),
('플랫폼 · 도구','AI 분석모델 자동협업 기술 개발 사업 제안서 작성 및 선정 후 테스트베드 플랫폼 개발. 서버 구축과 MLOps 환경 구성, Python·GStreamer 기반 멀티미디어 송신 도구 개발.')],['rtos','serial-simulator','mds','model-transition']),
('2024.07 — 2024.12','AWS InfraOps','데이터센터 오퍼레이터','서버 모니터링과 하드웨어 장애 대응', [('장비 운영','서버 성능 모니터링, 하드웨어 장애 진단과 고장 장비 교체. 서버 설치·시스템 구성·철거·유지보수와 긴급 장애 시 현장 초동 조치.')],[]),
('2023.12 — 2024.05','멀티캠퍼스','SSAFY 프로젝트 실습코치','약 30건의 프로젝트 컨설팅과 팀별 개발 범위 조율',[('프로젝트 코칭','기업 연계 프로젝트를 담당하고 교육생 프로젝트 약 30건을 컨설팅했습니다. 기획안을 검토하고 남은 개발 기간에 맞춰 구현 범위를 조율했습니다.'),('교육','Jira를 활용한 협업과 프로젝트 발표 기법을 교육했습니다. 아래 SSAFY 수료 프로젝트는 코치로 합류하기 전 직접 진행한 작업입니다.')],[]),
('2023','삼성 청년 SW 아카데미','SSAFY 9기 · 소프트웨어 교육','팀 프로젝트 개발, 팀장 및 발표 경험',[('프로젝트 · 수상','PiYou 팀장 및 결선 발표 · 자율 프로젝트 전국 1등. CodeHive · 공통 프로젝트 우수상. Billage 팀장 · 백엔드와 인프라 개발. 수상은 팀 공동 성과입니다.')],['piyou','billage','codehive']),
('2020.03 — 2022.06','대한민국 육군','정보통신장교','이중화 서버 운영과 장애 대응, 인사·행정 조율',[('체계관리소대장 · 2020.03–2021.05','IBM PowerHA(HACMP) 기반 이중화 서버 운영과 장애 대응팀 지휘. 전원 장애 시 예비 서버의 서비스 유지와 주 서버 복구 후 데이터 유실 여부를 확인했습니다.'),('저장 공간 장애 대응','연합훈련 중 Oracle 아카이브 로그 증가로 부족해진 저장 공간을 확보했습니다. 이후 백업 설정 변경과 군단 서버 저장 용량 증설에 참여했습니다.'),('인사과장 · 2021.06–2022.06','인사·재정·교육·복지와 방역 업무를 조율했습니다. 복무 중 상장·표창을 수상했습니다.')],[])
]
copy=[('RS232 통신 모의 프로그램','장비 연동 시험을 위한 송수신·통신 설정·기록 조회 도구. 화면과 소프트웨어 구조를 설계하고 비동기 통신·SQLite 데이터 처리·로그 분석을 구현했습니다.'),('생성형 AI 및 RAG 기반 대화형 전술참모 시스템','생성형 AI와 문서 검색을 결합한 대화형 응용 소프트웨어. 관련 자료를 검색하고 대화 맥락에 연결하는 시스템 작성에 참여했습니다.'),('언리얼 엔진 기반 자기방호 시뮬레이션 엔진','언리얼 엔진을 활용한 자기방호 시뮬레이션 소프트웨어 작성에 참여했습니다.'),('시뮬레이션용 리눅스 기반 조이스틱 호환성 검증 소프트웨어','리눅스 환경에서 조이스틱 입력과 시뮬레이션 연동 호환성을 확인하는 소프트웨어 작성에 참여했습니다.')]
head='''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>최하영 · Software Engineer · Portfolio v2</title><meta name="description" content="최하영의 경력과 대표 프로젝트. 실시간 제어 소프트웨어, 장비 연동 도구, 백엔드와 AI 플랫폼."><meta name="theme-color" content="#172d4d"><link rel="canonical" href="https://headfish96.github.io/Headfish96/developer-v2.html"><link rel="icon" href="assets/favicon.svg"><link rel="preload" href="assets/PretendardVariable.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="v2/portfolio-v2.css"></head><body class="v2-home"><a class="skip" href="#main">본문으로 이동</a><header class="v2-header"><div class="v2-wrap"><a class="v2-brand" href="developer-v2.html">Headfish96<span>.</span></a><nav aria-label="주 메뉴"><a href="#projects">Projects</a><a href="#experience">Experience</a><a href="index.html">교육 · 코칭</a></nav></div></header><main id="main" class="v2-wrap"><section class="v2-hero"><p class="eyebrow">HAYOUNG CHOI / SOFTWARE ENGINEER</p><h1>장비의 동작부터<br>서비스의 흐름까지<span>.</span></h1><p class="hero-intro">실시간 제어 소프트웨어와 장비 연동 도구를 개발합니다.<br>서버 운영, 백엔드 개발, 프로젝트 코칭을 거쳐<br>지금은 시험 도구와 AI 플랫폼을 만들고 있습니다.</p><a class="v2-button" href="#projects">프로젝트 살펴보기</a></section>'''
summary='<section class="career-overview" aria-label="경력 요약">'+''.join(f'<a href="#career-{i}"><span>{esc(c[0])}</span><strong>{esc(c[1])}</strong><p>{esc(c[2])}</p></a>' for i,c in enumerate(career) if i!=3)+'</section>'
copyright='<section class="v2-section copyright" id="copyright"><div class="v2-section-head"><div><p class="eyebrow">COPYRIGHT</p><h2>저작권 등록 소프트웨어</h2></div><p>직접 개발하고 작성에 참여한 프로그램 4건</p></div><div class="copyright-grid">'+''.join(f'<article><span class="mini-label">컴퓨터프로그램저작물</span><h3>{esc(t)}</h3><p>{esc(b)}</p></article>' for t,b in copy)+'</div><p class="v2-note">회사 업무로 작성한 프로그램은 개발·작성 기여를 소개합니다. 등록 사실과 개인의 저작재산권 소유는 구분합니다.</p></section>'
cards=''
for id in order:
 p=projects[id]; href=f'v2/projects/{id}.html'
 cards+=f'<article class="v2-project" id="{id}"><div class="project-copy"><p class="eyebrow">{esc(p["category"])}</p><h3><a href="{href}">{esc(p["display"])}</a></h3><p>{esc(p["subtitle"])}</p><a class="project-read" href="{href}">프로젝트 상세 보기</a></div><a class="project-cover" href="{href}" aria-label="{esc(p["display"])} 상세 보기"><img class="project-illustration" src="v2/assets/{id}-cutout.webp" width="768" height="512" alt="{esc(p["display"])}의 용도를 표현한 일러스트" loading="lazy">{tech_markup(id,"v2/")}</a><div class="project-info"><strong>{esc(p["role"])}</strong><span class="v2-status">{esc(p["status"])}</span><ul class="tags">'+''.join(f'<li>{esc(t)}</li>' for t in p['tags'][:4])+'</ul></div></article>'
projects_html='<section class="v2-section" id="projects"><div class="v2-section-head"><div><p class="eyebrow">PROJECTS</p><h2>직접 만들고, 함께 완성한 프로젝트</h2></div><p>대표 작업을 중심으로<br>맡은 역할과 구현 과정을 정리했습니다.</p></div>'+cards+'</section>'
milestones={
4:[
 ('2020.03 — 2021.05','체계관리소대장 · 이중화 서버 운영','IBM PowerHA(HACMP) 기반 서버를 운영하고 장애 대응팀을 이끌었습니다. 전원 장애 시 예비 서버의 서비스 유지와 주 서버 복구 후 데이터 유실 여부를 점검했습니다.',None,''),
 ('체계관리소대장 재직 중','Oracle 저장 공간 장애 대응','연합훈련 중 아카이브 로그가 급증해 부족해진 공간을 확보했습니다. 훈련 이후 백업 설정 변경과 군단 서버 저장 용량 증설에 참여했습니다.',None,''),
 ('2021.06 — 2022.06','인사과장 · 부서 업무 조율','인사·재정·교육·복지와 방역 업무를 조율했습니다. 복무 중 상장·표창을 수상했습니다.',None,'상장 · 표창 수상')],
3:[
 ('2023.07.10 — 08.18','CodeHive · 알고리즘 스터디 플랫폼','기획·발표·백엔드를 담당했습니다. 공동 편집과 코드 실행 결과 공유를 한 스터디 흐름에 연결했습니다.','codehive','SSAFY 공통 프로젝트 우수상 · 팀 수상'),
 ('2023.08.21 — 10.06','Billage · 모의 금융 API 연동','6인 팀장으로 기획·발표·백엔드·인프라를 맡았습니다. 차용증·거래 관리 서비스와 은행·마이데이터·오픈뱅킹 역할의 모의 서비스를 구성했습니다.','billage',''),
 ('2023.10.10 — 11.30','PiYou · 온디바이스 AI 비전 인식','6인 팀장 및 결선 발표를 맡고 백엔드·AI 적용에 참여했습니다. 기기에서 인식한 얼굴·손의 움직임을 식사·양치 게임에 연결했습니다.','piyou','SSAFY 자율 프로젝트 전국 1등 · 팀 수상')],
2:[('2023.12 — 2024.05','기업 연계 프로젝트 코칭 · 약 30건 컨설팅','교육생 기획안을 검토하고 남은 기간에 맞춰 구현 범위를 조율했습니다. Jira 협업과 프로젝트 발표 기법을 교육했습니다.',None,'')],
1:[('2024.07 — 12','데이터센터 서버 운영 · 현장 장애 대응','서버 성능 모니터링, 하드웨어 장애 진단·교체, 설치·시스템 구성·철거·유지보수를 수행했습니다. 긴급 장애 시 현장에서 초동 조치를 맡았습니다.',None,'')],
0:[
 ('2025 — 현재','C · VxWorks 제어 소프트웨어 개발','제어 소프트웨어 개발·유지보수와 장비 시험평가에 참여했습니다. 반복되는 메모리 충돌을 추적해 태스크를 수정하고, 장비 통신 설정 개선을 고객사와 협의했습니다.','rtos',''),
 ('재직 중','RS232 통신 모의 프로그램 개발 · 저작권 등록','화면·구조 설계와 비동기 통신·SQLite·로그를 구현했습니다. 재전송과 중복 응답의 발생 순서를 추적하는 장비 연동 시험 도구를 만들었습니다.','serial-simulator','프로그램 저작권 등록'),
 ('2026','Kubernetes 기반 AI 모델 세트 전환 연구','필요한 AI 모델을 한 묶음으로 전환하는 컨트롤러를 설계하고 모의 환경 비교 실험을 수행했습니다. 한국통신학회 2026년 하계종합학술발표회 제1저자로 발표했습니다.','model-transition','학술발표 · 제1저자'),
 ('개발 중','MDS · 미디어와 부가 데이터 동기화','Python·GStreamer로 시험 데이터를 반복 입력하는 도구를 개발하고 있습니다. 프레임 재생 시각과 부가 데이터를 맞추고 클립 경계의 중복 전송을 검사했습니다.','mds',''),
 ('재직 중','AI 테스트베드 · 서버와 MLOps 환경','AI 분석모델 자동협업 기술 개발 사업 제안서를 작성하고, 과제 선정 후 테스트베드 플랫폼 개발을 담당했습니다. 서버 구축과 MLOps 환경을 구성했습니다.',None,'')]
}
experiences=''
for i in [4,3,2,1,0]:
 date,org,role,desc,items,ids=career[i]
 events=''
 for when,title,body,project,award in milestones[i]:
  link=f'<a class="milestone-project" href="v2/projects/{project}.html">{esc(projects[project]["display"])} 상세 보기</a>' if project else ''
  badge=f'<span class="milestone-award">{esc(award)}</span>' if award else ''
  events+=f'<li class="milestone"><time>{esc(when)}</time><h4>{esc(title)}</h4><p>{esc(body)}</p>{badge}{link}</li>'
 experiences+=f'<li class="career-node"><details class="career-detail" id="career-{i}"><summary><span class="career-date">{date}</span><span class="career-heading"><strong>{org}</strong><span class="career-role">{role}</span><span class="career-desc">{desc}</span></span><span class="toggle" aria-hidden="true"></span></summary><div class="career-body"><ol class="milestones">{events}</ol></div></details></li>'
experience='<section class="v2-section" id="experience"><div class="v2-section-head"><div><p class="eyebrow">EXPERIENCE</p><h2>경력과 프로젝트를 잇는 타임라인</h2></div><p>경력을 펼치면 기간별 업무·프로젝트·수상을<br>시간의 흐름에 따라 볼 수 있습니다.</p></div><ol class="career-timeline" aria-label="경력 타임라인">'+experiences+'</ol></section>'
footer='''</main><footer class="v2-footer"><div class="v2-wrap"><p><strong>최하영 · Headfish96</strong><br>Software Engineer</p><a href="https://github.com/Headfish96">GitHub</a><p>Portfolio v2 · 2026.11</p></div><details class="brand-credits v2-wrap"><summary>기술 로고 출처</summary><p><a href="https://commons.wikimedia.org/wiki/File:VxWorks_textlogo.svg">VxWorks · Wind River 상표 / Wikimedia Commons 벡터 재현</a> · <a href="https://www.python.org/community/logos/">Python</a> · <a href="https://gstreamer.freedesktop.org/artwork/">GStreamer</a> · <a href="https://github.com/cncf/artwork/tree/main/projects/kubernetes">Kubernetes / CNCF</a> · <a href="https://ai.google.dev/edge/mediapipe/solutions/guide">MediaPipe</a> · <a href="https://unity.com/legal/branding-trademarks">Unity</a> · <a href="https://spring.io/trademarks">Spring</a></p><p>기술 로고는 각 권리자의 상표이며 사용 기술을 식별하기 위해 표시했습니다. This website is not sponsored by or affiliated with Unity Technologies or its affiliates. Unity and the Unity logo are trademarks or registered trademarks of Unity Technologies or its affiliates in the U.S. and elsewhere.</p></details></footer><script>function openCareer(){const el=document.querySelector(location.hash.startsWith('#career-')?location.hash:'#no-career');if(el&&el.tagName==='DETAILS')el.open=true}addEventListener('hashchange',openCareer);openCareer();</script></body></html>'''
(D/'developer-v2.html').write_text(head+summary+copyright+projects_html+experience+footer)
