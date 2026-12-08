// 여덟 프로젝트 정보.
// id 는 주소(/projects/1)에 쓰이므로 한 번 정하면 바꾸지 않는다.
export const projects = [
  {
    id: 1, title: 'AI 챗봇', category: 'AI', featured: true,
    summary: '스트리밍 응답과 대화 기록',
    period: '2026.09', chapter: '5장',
    stack: ['FastAPI', 'OpenAI', 'Vue 3', 'PostgreSQL'],
    repo: 'https://github.com/gitaidev1004/ai-chatbot',
    demo: 'https://portfolio.example.com/demo/chat',
    role: [
      'SSE 스트리밍으로 응답을 조각 단위 전송',
      '대화 기록 저장과 최근 10건 문맥 유지',
      '토큰 사용량 기록으로 비용 추적',
    ],
    why: '응답이 길어 전체를 기다리면 체감 지연이 커지므로 스트리밍을 '
       + '선택했습니다. Nginx 버퍼링을 꺼야 배포 후에도 동작한다는 '
       + '점을 확인했습니다.',
    trouble: '배포 직후 응답이 한꺼번에 도착했습니다. Nginx의 '
           + 'proxy_buffering 을 off 로 바꿔 해결했습니다.',
  },
  {
    id: 2, title: 'PDF 질의응답', category: 'AI', featured: true,
    summary: 'RAG 기반 문서 검색',
    period: '2026.09', chapter: '5장',
    stack: ['LangChain', 'pgvector', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/pdf-qa',
    demo: '',
    role: [
      'PDF를 1000자 단위로 잘라 임베딩 후 저장',
      '질문과 가까운 조각 네 개를 찾아 근거로 제시',
      '근거 문서 조각을 화면에 함께 표시',
    ],
    why: '모델이 지어내는 답을 줄이려면 근거를 함께 보여 주어야 한다고 '
       + '판단해 RAG 구조를 택했습니다.',
    trouble: '조각을 너무 잘게 자르니 문맥이 끊겼습니다. 1000자에 '
           + '200자를 겹치게 잘라 해결했습니다.',
  },
  {
    id: 3, title: '블로그 생성기', category: 'AI', featured: false,
    summary: '프롬프트 기반 초안 작성',
    period: '2026.09', chapter: '5장',
    stack: ['LangChain', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/blog-gen',
    demo: '',
    role: [
      '제목·대상·분량을 받아 초안 생성',
      '말투 선택지를 프롬프트 변수로 처리',
      '생성 결과 마크다운 미리보기',
    ],
    why: '프롬프트를 코드에 박지 않고 템플릿으로 분리해, 문구만 '
       + '고쳐도 결과가 바뀌도록 만들었습니다.',
    trouble: '같은 입력에도 분량이 들쭉날쭉했습니다. 글자 수 범위를 '
           + '프롬프트에 명시해 안정시켰습니다.',
  },
  {
    id: 4, title: 'AI 번역기', category: 'AI', featured: false,
    summary: '용어집 적용 번역',
    period: '2026.10', chapter: '5장',
    stack: ['OpenAI', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/ai-translate',
    demo: '',
    role: [
      '분야별 용어집을 프롬프트에 주입',
      '원문·번역문 좌우 비교 화면',
      '번역 이력 저장과 재사용',
    ],
    why: '일반 번역기는 전문 용어를 매번 다르게 옮깁니다. 용어집을 '
       + '함께 넘겨 표기를 고정했습니다.',
    trouble: '용어집이 길어지자 토큰 비용이 늘었습니다. 원문에 등장한 '
           + '용어만 골라 넘기도록 바꿨습니다.',
  },
  {
    id: 5, title: 'AI LMS', category: '풀스택', featured: true,
    summary: '강의 자동 요약과 진도 관리',
    period: '2026.10', chapter: '6장',
    stack: ['Spring Boot 4', 'JPA', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/ai-lms',
    demo: '',
    role: [
      '강의·수강·진도 도메인 설계와 JPA 매핑',
      'Spring Boot에서 AI 서버를 호출해 요약 생성',
      '진도율 집계 쿼리와 관리자 화면',
    ],
    why: '요약은 느리고 실패할 수 있어, 본체 서버와 AI 서버를 나누고 '
       + '실패해도 강의 열람은 되도록 설계했습니다.',
    trouble: '요약 호출이 길어 화면이 멈췄습니다. 비동기로 바꾸고 '
           + '완료 전에는 "생성 중"을 표시했습니다.',
  },
  {
    id: 6, title: 'AI 쇼핑몰', category: '풀스택', featured: false,
    summary: '리뷰 요약과 감성 분석',
    period: '2026.10', chapter: '6장',
    stack: ['Spring Boot 4', 'JPA', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/ai-shop',
    demo: '',
    role: [
      '상품·리뷰·주문 도메인 설계',
      '리뷰 다건을 묶어 한 번에 요약',
      '긍정·부정 비율 집계와 표시',
    ],
    why: '리뷰를 한 건씩 호출하면 비용이 커져, 최근 리뷰를 모아 '
       + '한 번에 요약하도록 묶었습니다.',
    trouble: '리뷰가 없는 상품에서 오류가 났습니다. 비어 있으면 '
           + '호출 자체를 건너뛰도록 막았습니다.',
  },
  {
    id: 7, title: 'AI 채용 매칭', category: '풀스택', featured: false,
    summary: '이력서와 공고 적합도 분석',
    period: '2026.11', chapter: '6장',
    stack: ['Spring Boot 4', 'JPA', 'FastAPI', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/ai-recruit',
    demo: '',
    role: [
      '공고·지원서 도메인 설계',
      '직무 관련 항목만 추려 모델에 전달',
      '적합도 점수와 근거 문장 표시',
    ],
    why: '성별·나이·출신 같은 직무와 무관한 정보는 모델에 넘기지 '
       + '않도록 분리했고, 점수는 참고 자료로만 쓰도록 화면에 '
       + '명시했습니다.',
    trouble: '같은 지원서에 점수가 매번 달라졌습니다. 평가 기준을 '
           + '항목별로 쪼개 점수 편차를 줄였습니다.',
  },
  {
    id: 8, title: '스마트 교통 분석', category: '인프라',
    featured: true, summary: '실시간 수집과 이상 감지',
    period: '2026.11', chapter: '6장',
    stack: ['Spring Boot 4', 'PostgreSQL', 'Redis', 'Vue 3'],
    repo: 'https://github.com/gitaidev1004/smart-traffic',
    demo: '',
    role: [
      '5초 간격 측정값 수집과 적재',
      '구간별 평균 속도 집계와 캐시',
      '임계값 초과 시 이상 구간 표시',
    ],
    why: '매 요청마다 집계하면 느려서, 집계 결과를 Redis에 담아 '
       + '짧게 재사용하도록 했습니다.',
    trouble: '데이터가 쌓이자 조회가 느려졌습니다. 측정 시각에 색인을 '
           + '만들어 응답 시간을 줄였습니다.',
  },
]

// 분류 단추에 쓸 목록 (중복 제거)
export const categories = ['전체', ...new Set(projects.map((p) => p.category))]
