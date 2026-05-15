import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: 'https://greatsong.github.io',
  base: '/pico-curriculum-36',
  integrations: [
    starlight({
      title: '피코·코딩·데이터·AI·클라우드 36차시',
      description: '재미있는 손코딩에서 시작해 데이터, AI 리터러시, 바이브코딩, 클라우드 대시보드, 협력 프로젝트로 성장하는 고등학교 정보 수업 36차시 학습자료',
      defaultLocale: 'root',
      locales: {
        root: { label: '한국어', lang: 'ko' },
      },
      sidebar: [
        {
          label: '들어가며',
          items: [
            { label: '한눈에 보기', link: '/intro/overview/' },
            { label: '마스터 가이드', link: '/intro/master-guide/' },
            { label: '하드웨어 점검 런북', link: '/intro/hardware-spotcheck/' },
          ],
        },
        {
          label: '1막. 재미있는 손코딩과 피코 반응 (1~6차시)',
          items: [
            { label: '01. 내 책상 무드등', link: '/lessons/01-mood-light/' },
            { label: '02. 버튼 감정등', link: '/lessons/02-button-emotion-light/' },
            { label: '03. 빛 반응 책상등', link: '/lessons/03-light-reactive-lamp/' },
            { label: '04. 교실 소음 신호등', link: '/lessons/04-classroom-noise-light/' },
            { label: '05. 반응속도 미니게임', link: '/lessons/05-reaction-speed-game/' },
            { label: '06. 내가 만든 장치 설명하기', link: '/lessons/06-explain-my-device/' },
          ],
        },
        {
          label: '2막. 데이터 수집과 직접 분석 (7~13차시)',
          items: [
            { label: '07. 한 순간의 값과 쌓인 데이터', link: '/lessons/07-stacked-data/' },
            { label: '08. CSV와 좋은 데이터 표', link: '/lessons/08-csv-good-table/' },
            { label: '09. 우리 반 데이터 산책', link: '/lessons/09-data-walk/' },
            { label: '10. 처음 그래프 그리기', link: '/lessons/10-first-graph/' },
            { label: '11. 이상한 데이터 찾기', link: '/lessons/11-weird-data/' },
            { label: '12. 데이터로 규칙 만들기', link: '/lessons/12-rules-from-data/' },
            { label: '13. 중간 미니 발표', link: '/lessons/13-mid-mini-presentation/' },
          ],
        },
        {
          label: '3막. AI 리터러시 (14~17차시)',
          items: [
            { label: '14. AI는 어떻게 도와주고 어떻게 틀릴까?', link: '/lessons/14-ai-can-be-wrong/' },
            { label: '15. 좋은 프롬프트 만들기', link: '/lessons/15-good-prompts/' },
            { label: '16. AI 코드 읽기 훈련', link: '/lessons/16-read-ai-code/' },
            { label: '17. AI 활용 윤리와 기록', link: '/lessons/17-ai-ethics-log/' },
          ],
        },
        {
          label: '4막. 바이브코딩과 대시보드 기초 (18~23차시)',
          items: [
            { label: '18. AI와 함께 그래프 개선하기', link: '/lessons/18-improve-graph-with-ai/' },
            { label: '19. AI와 디버깅하기', link: '/lessons/19-debug-with-ai/' },
            { label: '20. 대시보드란 무엇인가?', link: '/lessons/20-what-is-dashboard/' },
            { label: '21. Streamlit 첫 대시보드', link: '/lessons/21-first-streamlit/' },
            { label: '22. 상태 메시지와 추천 문구', link: '/lessons/22-status-messages/' },
            { label: '23. 대시보드 중간 공유', link: '/lessons/23-dashboard-share/' },
          ],
        },
        {
          label: '5막. 클라우드·여러 피코·웹 GitHub·API (24~28차시)',
          items: [
            { label: '24. Google Sheets 클라우드 데이터 공책', link: '/lessons/24-google-sheets-notebook/' },
            { label: '25. 여러 피코 데이터 통합 분석', link: '/lessons/25-merge-team-data/' },
            { label: '26. 웹 GitHub 프로젝트 전시 폴더', link: '/lessons/26-web-github-folder/' },
            { label: '27. Streamlit Cloud 배포', link: '/lessons/27-streamlit-cloud-deploy/' },
            { label: '28. API로 세상 데이터와 연결하기', link: '/lessons/28-api-external-data/' },
          ],
        },
        {
          label: '6막. 최종 프로젝트와 메이커 페어 (29~36차시)',
          items: [
            { label: '29. 최종 프로젝트 기획', link: '/lessons/29-final-project-plan/' },
            { label: '30. 장치 제작과 손코딩 정리', link: '/lessons/30-device-and-code/' },
            { label: '31. 데이터 수집과 클라우드 업로드', link: '/lessons/31-collect-and-upload/' },
            { label: '32. 분석과 대시보드 개선', link: '/lessons/32-analyze-and-improve/' },
            { label: '33. GitHub 프로젝트 페이지 정리', link: '/lessons/33-github-readme-finalize/' },
            { label: '34. API 또는 선택 확장 기능', link: '/lessons/34-api-or-extension/' },
            { label: '35. 클래스 메이커 페어', link: '/lessons/35-class-maker-fair/' },
            { label: '36. 성찰과 다음 버전', link: '/lessons/36-reflect-next-version/' },
          ],
        },
      ],
      lastUpdated: true,
      pagination: true,
    }),
  ],
});
