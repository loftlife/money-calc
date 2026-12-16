# 머니척척

연봉 실수령액, 퇴직금, 대출 이자 등 돈 계산기 모음 (2026년 기준). 정적 사이트라 서버가 필요 없어요.

## 구조
- `site/` : 실제로 배포되는 사이트 (HTML, `assets/style.css`, `assets/app.js`)
- `build/build.py` : 페이지 생성기. 계산기 설명글·입력칸·메뉴를 고친 뒤 `python3 build/build.py` 를 실행하면 `site/*.html` 이 다시 만들어져요.
- 계산 로직은 `site/assets/app.js` 에 있어요.

## 배포 (GitHub Pages)
`main` 브랜치에 올리면 `.github/workflows/pages.yml` 이 `site/` 폴더를 GitHub Pages로 자동 배포해요.
처음 한 번만 저장소 Settings → Pages → Source 를 **GitHub Actions** 로 바꿔 주세요.
주소: https://money.chuckchuck.kr (가비아 DNS: CNAME money → supabosh.github.io.)
