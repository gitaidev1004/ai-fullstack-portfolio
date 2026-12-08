// 사이트 전체에서 쓰는 내 정보.
// 이 파일만 고치면 모든 화면에 반영된다.
export const profile = {
  name: '김기태',
  role: 'AI 풀스택 개발자',
  tagline: [
    'FastAPI와 Spring Boot로 AI 서비스를 설계하고,',
    'Vue 3으로 화면까지 완성해 AWS에 배포합니다.',
  ],
  email: 'gitaidev1004@example.com',
  github: 'https://github.com/gitaidev1004',
  githubUser: 'gitaidev1004',   // 8.6절 GitHub 연동에서 사용
  location: '대한민국 서울',

  // 첫 화면 오른쪽 요약 카드
  summary: [
    { label: '경력', value: '신입 (포트폴리오 8건)' },
    { label: '주 기술', value: 'Java 21 · Python 3.12' },
    { label: '프레임워크', value: 'Spring Boot 4 · FastAPI' },
    { label: '프론트', value: 'Vue 3 · Vite · Pinia' },
    { label: '인프라', value: 'Docker · AWS · Actions' },
  ],

  // 첫 화면 가운데 숫자 띠
  stats: [
    { value: '8', label: '완성 프로젝트' },
    { value: '3', label: '서버 구성' },
    { value: '24', label: 'GitHub 커밋/주' },
    { value: '99.8%', label: '배포 성공률' },
  ],
}
