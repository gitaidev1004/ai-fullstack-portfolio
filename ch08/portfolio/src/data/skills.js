// 분야별 기술 목록.
// level 은 0~100 이며, '프로젝트에 적용한 범위'를 기준으로 적는다.
//   90 이상 : 혼자 설계부터 배포까지 해 봤다
//   70~89   : 프로젝트에 적용해 동작시켜 봤다
//   50~69   : 예제 수준으로 다뤄 봤다
export const skillGroups = [
  {
    name: '백엔드',
    color: '#2563eb',
    items: [
      { name: 'Java 21 / Spring Boot 4', level: 85 },
      { name: 'Python 3.12 / FastAPI', level: 90 },
      { name: 'JPA / Hibernate', level: 75 },
      { name: 'PostgreSQL', level: 80 },
    ],
  },
  {
    name: 'AI',
    color: '#7c3aed',
    items: [
      { name: 'OpenAI API', level: 88 },
      { name: 'LangChain', level: 78 },
      { name: 'RAG / pgvector', level: 72 },
      { name: '프롬프트 설계', level: 85 },
    ],
  },
  // 프론트엔드·인프라 묶음도 같은 형태로 이어서 적는다.
  // (네 묶음 전체는 내려받은 소스의 같은 파일에 있다)
]
