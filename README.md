# Gmail Test Automation Playwright

Gmail 웹 회원가입 플로우를 Playwright Python과 pytest로 자동화한 프로젝트입니다.

기존 Selenium 기반 웹 테스트를 Playwright 구조로 전환한 저장소이며, Appium/Android 분기 없이 웹 브라우저 테스트만 다룹니다. 테스트는 실제 Google/Gmail 웹 화면을 대상으로 실행되므로 Google UI, 정책, 계정 생성 제한, CAPTCHA/전화번호 인증 화면 변화에 영향을 받을 수 있습니다.

## 주요 기능

- Gmail 소개 페이지에서 로그인 페이지로 이동
- Google 로그인 페이지에서 개인용 계정 만들기 진입
- 회원가입 단계별 입력값 검증
  - 이름
  - 생년월일과 성별
  - Gmail 주소
  - 비밀번호와 비밀번호 확인
- 회원가입 happy path smoke test
- Page Object 패턴 기반의 페이지/로케이터 분리
- pytest-playwright 기반 브라우저 실행
- 실패 시 Allure 리포트에 스크린샷 첨부
- headed 병렬 실행 안정화를 위한 xdist 의존성 포함

## 프로젝트 구조

```text
.
├── conftest.py
├── pyproject.toml
├── src
│   ├── base_page.py
│   ├── utils.py
│   └── web
│       ├── locators
│       │   ├── gmail_home_page_locator.py
│       │   ├── google_login_page_locator.py
│       │   └── google_signup_page_locator.py
│       └── pages
│           ├── gmail_home_page.py
│           ├── google_login_page.py
│           └── google_signup_page.py
└── tests
    ├── run/web
    │   ├── test_01_google_create_account.py
    │   ├── test_02_google_birthday_and_gender.py
    │   ├── test_03_google_mail_address.py
    │   ├── test_04_google_password.py
    │   └── test_google_signup_happycase.py
    └── suite
        └── suite_gmail_signup.py
```

## 구성 요소

### `conftest.py`

pytest와 Playwright 실행 환경을 정의합니다.

- 기본 진입 URL: `https://www.google.com/intl/ko/gmail/about/`
- 브라우저 컨텍스트 설정
  - user agent
  - `1920x1080` viewport
  - `ko-KR` locale
- 각 테스트 시작 시 Gmail 소개 페이지로 이동
- 테스트 실패 시 현재 페이지 스크린샷을 Allure 첨부 파일로 저장

### `src/base_page.py`

Playwright Page Object의 공통 동작을 제공합니다.

- Selenium 스타일 locator tuple을 Playwright selector로 변환
- 단일/복수 요소 탐색
- visible wait
- click, fill, text 조회
- timeout 발생 시 boolean 검증 처리

### `src/web/pages`

실제 화면 동작을 담당하는 Page Object입니다.

- `GmailHomePage`: Gmail 홈 화면 확인, 쿠키 동의 처리, 로그인 팝업 이동
- `GoogleLoginPage`: 로그인 화면 확인, 계정 만들기 메뉴 진입
- `GoogleSignUpPage`: 회원가입 단계별 입력, 드롭다운 선택, 에러 메시지 확인

### `src/web/locators`

페이지별 locator를 모아둔 계층입니다. Google 화면의 DOM이 바뀌면 우선 이 파일들을 확인하는 것이 좋습니다.

### `tests/suite/suite_gmail_signup.py`

여러 테스트에서 반복되는 회원가입 진입 단계를 step 단위로 묶은 테스트 시나리오 헬퍼입니다.

## 테스트 범위

| 파일 | 검증 내용 |
| --- | --- |
| `test_01_google_create_account.py` | 이름 입력값 검증 |
| `test_02_google_birthday_and_gender.py` | 생년월일, 성별, 맞춤 성별 입력값 검증 |
| `test_03_google_mail_address.py` | Gmail 주소 형식, 길이, 중복 메시지 검증 |
| `test_04_google_password.py` | 비밀번호 필수값, 길이, 조합, 일치 여부, 비밀번호 보기 검증 |
| `test_google_signup_happycase.py` | 이름부터 비밀번호 입력 이후 추가 정보 확인 화면까지의 기본 happy path |

## 테스트 케이스 상세

### 이름 입력값 검증

`test_01_google_create_account.py`는 계정 만들기 첫 단계에서 성/이름 입력값에 따른 에러 메시지를 확인합니다.

| 이름 | 성 | 기대 메시지 | 기대 결과 |
| --- | --- | --- | --- |
| 빈 값 | 빈 값 | `이름을 입력하세요.` | 표시됨 |
| 공백 | 빈 값 | `이름을 입력하세요.` | 표시됨 |
| `유 다훈` | `다 훈` | `이름을 정확하게` | 표시되지 않음 |
| `!@#$` | 빈 값 | `이름을 정확하게` | 표시됨 |
| `1234` | 빈 값 | `이름을 정확하게` | 표시되지 않음 |
| `유14` | 빈 값 | `이름을 정확하게` | 표시되지 않음 |
| `유14다훈` | 빈 값 | `이름을 정확하게` | 표시되지 않음 |
| `유다훈` | `!@#$` | `이름을 정확하게` | 표시됨 |
| `1234` | `!@#$` | `이름을 정확하게` | 표시됨 |

### 생년월일/성별 입력값 검증

`test_02_google_birthday_and_gender.py`는 기본 정보 단계에서 생년월일, 성별, 맞춤 성별, 호칭 선택 검증을 함께 수행합니다. `None`은 테스트 헬퍼의 기본 정상값을 입력한다는 뜻이고, 빈 값은 실제로 비워둔다는 뜻입니다.

| 케이스 | 연도 | 월 | 일 | 성별 | 맞춤 성별 | 호칭 | 주요 기대값 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `no_input_birthday_and_input_gender` | 빈 값 | 빈 값 | 빈 값 | 남자 | 빈 값 | 빈 값 | 날짜 오류 표시 |
| `no_input_year_and_other_input` | 빈 값 | 기본값 | 기본값 | 남자 | 빈 값 | 빈 값 | 날짜 오류 표시 |
| `no_input_month_and_other_input` | 기본값 | 빈 값 | 기본값 | 남자 | 빈 값 | 빈 값 | 날짜 오류 표시 |
| `no_input_date_and_other_input` | 기본값 | 기본값 | 빈 값 | 남자 | 빈 값 | 빈 값 | 날짜 오류 표시 |
| `input_minus_year_and_other_input` | `-120` | 기본값 | 기본값 | 남자 | 빈 값 | 빈 값 | 유효한 날짜 오류 표시 |
| `input_past_old_year_and_other_input` | `1800` | 기본값 | 기본값 | 남자 | 빈 값 | 빈 값 | 유효한 날짜 오류 표시 |
| `input_three_character_year_and_other_input` | `199` | 기본값 | 기본값 | 남자 | 빈 값 | 빈 값 | 유효한 날짜 오류 표시 |
| `input_three_character_day_and_other_input` | 기본값 | 기본값 | `121` | 남자 | 빈 값 | 빈 값 | 다음 단계 이동 확인 |
| `input_leap_day_on_leap_year_and_other_input` | `2020` | `2` | `29` | 남자 | 빈 값 | 빈 값 | 다음 단계 이동 확인 |
| `input_leap_day_on_not_leap_year_and_other_input` | `2019` | `2` | `29` | 남자 | 빈 값 | 빈 값 | 유효한 날짜 오류 표시 |
| `input_minus_day_and_other_input` | 기본값 | 기본값 | `-9` | 남자 | 빈 값 | 빈 값 | 유효한 날짜 오류 표시 |
| `no_input_gender_and_other_input` | 기본값 | 기본값 | 기본값 | 빈 값 | 빈 값 | 빈 값 | 성별 선택 오류 표시 |
| `gender_woman_and_other_input` | 기본값 | 기본값 | 기본값 | 여자 | 빈 값 | 빈 값 | 다음 단계 이동 확인 |
| `not_open_and_other_input` | 기본값 | 기본값 | 기본값 | 공개 안함 | 빈 값 | 빈 값 | 다음 단계 이동 확인 |
| `custom_gender_no_input_and_other_input` | 기본값 | 기본값 | 기본값 | 맞춤 | 빈 값 | 빈 값 | 호칭/맞춤 성별 오류 표시 |
| `custom_gender_character_and_no_input_genderpronoun_and_other_input` | 기본값 | 기본값 | 기본값 | 맞춤 | `가나다` | 빈 값 | 호칭 오류 표시 |
| `pairwise_2` | 기본값 | 빈 값 | 기본값 | 공개 안함 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_3` | 빈 값 | 빈 값 | 빈 값 | 맞춤 | `가나다` | 빈 값 | 생년월일/호칭 오류 표시 |
| `pairwise_4` | 빈 값 | 빈 값 | 빈 값 | 공개 안함 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_6` | 기본값 | 빈 값 | 기본값 | 공개 안함 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_8` | 빈 값 | 기본값 | 기본값 | 남자 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_9` | 기본값 | 빈 값 | 기본값 | 맞춤 | 빈 값 | 여자 | 생년월일/맞춤 성별 오류 표시 |
| `pairwise_10` | 기본값 | 기본값 | 빈 값 | 여자 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_11` | 기본값 | 기본값 | 빈 값 | 맞춤 | `가나다` | 남자 | 생년월일 오류 표시 |
| `pairwise_12` | 빈 값 | 기본값 | 기본값 | 맞춤 | `가나다` | 기타 | 생년월일 오류 표시 |
| `pairwise_13` | 빈 값 | 빈 값 | 빈 값 | 남자 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_14` | 빈 값 | 빈 값 | 빈 값 | 여자 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `pairwise_15` | 기본값 | 빈 값 | 기본값 | 여자 | 빈 값 | 빈 값 | 생년월일 오류 표시 |
| `no_input_birthday_and_gender` | 빈 값 | 빈 값 | 빈 값 | 빈 값 | 빈 값 | 빈 값 | 날짜/성별 오류 표시 |
| `no_input_birthday_and_custom_gender` | 빈 값 | 빈 값 | 빈 값 | 맞춤 | 빈 값 | 빈 값 | 날짜/호칭/맞춤 성별 오류 표시 |
| `custom_gender_character_and_no_input_genderpronoun_and_birthday` | 빈 값 | 빈 값 | 빈 값 | 맞춤 | `가나다` | 빈 값 | 생년월일/호칭 오류 표시 |
| `custom_gender_pronoun_and_other_no_input` | 빈 값 | 빈 값 | 빈 값 | 맞춤 | 빈 값 | 남자 | 생년월일/맞춤 성별 오류 표시 |

### Gmail 주소 입력값 검증

`test_03_google_mail_address.py`는 직접 Gmail 주소를 만드는 옵션을 선택한 뒤 사용자 이름 입력값을 검증합니다.

| Gmail 주소 | 기대 메시지 | 기대 결과 |
| --- | --- | --- |
| 빈 값 | `Gmail 주소를 입력하세요.` | 표시됨 |
| 공백 | `필수 입력란은 반드시 입력해야 합니다` | 표시됨 |
| `!@#` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `유다훈테스트` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `19911107` | `하나의 알파벳 문자` | 표시됨 |
| `04024` | `사용자 이름은 6자에서 30자` | 표시됨 |
| `04024a` | `사용자 이름은 6자에서 30자` | 표시되지 않음 |
| `04024a04024asdsd232145121asdzx` | `사용자 이름은 6자에서 30자` | 표시되지 않음 |
| `04024a04024asdsd232145121asdzxsds` | `사용자 이름은 6자에서 30자` | 표시됨 |
| `dahun4032` | `이미 사용 중인 사용자 이름입니다.` | 표시됨 |
| `dahun4032!^%#$` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `portfolio.mail_ydh@naver.com` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `PORTFOLIOMAIL_ydh` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `PORTworkFOLIO_ydh` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시됨 |
| `PORTFOLIOMAIL12` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시되지 않음 |
| `PORTFOLIO.MAIL12` | `글자(a-z), 숫자(0-9) 및 마침표(.)만 입력할 수 있습니다.` | 표시되지 않음 |

### 비밀번호 입력값 검증

`test_04_google_password.py`는 비밀번호와 비밀번호 확인 필드의 필수값, 길이, 조합, 일치 여부를 검증합니다.

| 케이스 | 비밀번호 | 비밀번호 확인 | 기대 메시지 | 기대 결과 |
| --- | --- | --- | --- | --- |
| `no_input_password_and_password_again` | 빈 값 | 빈 값 | `비밀번호를 입력` | 표시됨 |
| `input_password_and_no_password_again` | `sadasdsd123231` | 빈 값 | `비밀번호 확인` | 표시됨 |
| `no_input_password_and_input_password_again` | 빈 값 | `sadasdsd123231` | `비밀번호를 입력` | 표시됨 |
| `input_password_and_input_different_password_again` | `1q2w3e4r5t!` | `1q2w3e4r5t!!` | `비밀번호가 일치하지 않았습니다.` | 표시됨 |
| `input_blank_password_and_input_blank_password_again` | 공백 | 공백 | `비밀번호는 공백으로 시작하거나 끝날 수 없습니다.` | 표시됨 |
| `input_first_blank_and_character_password_and_password_again` | ` 1q2w3e4r5t!!` | ` 1q2w3e4r5t!!` | `비밀번호는 공백으로 시작하거나 끝날 수 없습니다.` | 표시됨 |
| `input_one_character_password_and_password_again` | `a` | `a` | `비밀번호는 8자 이상` | 표시됨 |
| `input_just_eight_character_password_and_password_again` | `homew12!` | `homew12!` | `비밀번호는 8자 이상` | 표시되지 않음 |
| `input_over_30_character_password_and_password_again` | `homew12!homew12!homew12!homew12!homew12!homew12!` | 동일 | `비밀번호는 8자 이상` | 표시되지 않음 |
| `just_english_character_password_and_password_again` | `qwerasdf` | `qwerasdf` | `문자, 숫자, 기호를 조합해 보세요` | 표시됨 |
| `english_and_number_character_password_and_password_again` | `1q2w3e4r5t` | `1q2w3e4r5t` | `문자, 숫자, 기호를 조합해 보세요` | 표시됨 |
| `special_character_and_number_character_password_and_password_again` | `123!@#$@!` | `123!@#$@!` | `문자, 숫자, 기호를 조합해 보세요` | 표시되지 않음 |
| `input_only_number_character_password_and_password_again` | `91827842` | `91827842` | `문자, 숫자, 기호를 조합해 보세요` | 표시됨 |
| `input_only_upper_english_character_password_and_password_again` | `QWERASDF` | `QWERASDF` | `문자, 숫자, 기호를 조합해 보세요` | 표시되지 않음 |
| `input_blank_between_character` | `1q2w 345` | `1q2w 345` | `문자, 숫자, 기호를 조합해 보세요` | 표시되지 않음 |

비밀번호 보기 체크박스 검증 케이스는 다음과 같습니다.

| 케이스 | 검증 내용 |
| --- | --- |
| 정상 패턴 입력 후 보기 체크 | 비밀번호와 비밀번호 확인 필드 값이 입력값과 동일하게 조회되는지 확인 |
| 영문만 입력 후 보기 체크 | 값이 유지되고 조합 오류 메시지가 표시되는지 확인 |
| 2자리 비밀번호 입력 후 보기 체크 | 값이 유지되고 8자 이상 오류 메시지가 표시되는지 확인 |
| 서로 다른 비밀번호 입력 후 보기 체크 | 비밀번호 값은 유지되고 확인 필드는 초기화되며 불일치 오류가 표시되는지 확인 |

### Happy Path

`test_google_signup_happycase.py`는 다음 순서로 기본 플로우가 이어지는지 확인합니다.

1. Gmail 소개 페이지에서 홈 이미지 확인
2. 로그인 버튼 클릭 후 Google 로그인 페이지 이동
3. 개인용 계정 만들기 선택
4. 이름 입력
5. 생년월일/성별 입력
6. Gmail 주소 생성
7. 비밀번호 입력
8. 추가 정보 확인 화면 진입 확인

## 요구 사항

- Python 3.11 이상
- Chromium 실행이 가능한 로컬 환경
- 네트워크 연결

프로젝트 의존성은 `pyproject.toml`에 정의되어 있습니다.

- `pytest`
- `pytest-playwright`
- `pytest-xdist`
- `allure-pytest`
- `ruff`

## 설치

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m playwright install chromium
```

## 실행 방법

전체 웹 테스트를 headed 모드로 실행합니다.

```bash
pytest tests/run/web --headed --browser chromium --alluredir=./report --color=no
```

브라우저 UI 없이 실행합니다.

```bash
pytest tests/run/web --headless --browser chromium --alluredir=./report --color=no
```

happy path만 실행합니다.

```bash
pytest tests/run/web/test_google_signup_happycase.py --headed --browser chromium --alluredir=./report --color=no
```

특정 검증 파일만 실행합니다.

```bash
pytest tests/run/web/test_04_google_password.py --headed --browser chromium --alluredir=./report --color=no
```

병렬 실행 예시는 다음과 같습니다.

```bash
pytest tests/run/web --headed --browser chromium -n 2 --alluredir=./report --color=no
```

Playwright trace를 실패 시점에 남기고 싶다면 다음 옵션을 추가할 수 있습니다.

```bash
pytest tests/run/web --headed --browser chromium --tracing retain-on-failure --alluredir=./report --color=no
```

## 리포트

테스트 실패 시 `conftest.py`의 hook이 현재 페이지 스크린샷을 Allure 첨부 파일로 저장합니다.

```bash
allure serve ./report
```

`allure` CLI가 설치되어 있지 않다면 Allure 공식 설치 방법에 따라 별도로 설치해야 합니다.

## 코드 품질 확인

```bash
python -m compileall src tests
ruff check .
pytest --collect-only -q
```

## 커밋 이력 요약

이 저장소의 현재 이력은 Playwright 전환 작업 중심으로 구성되어 있습니다.

| 커밋 | 내용 |
| --- | --- |
| `19d0a5a` | Playwright 전환 프로젝트 초기 구조 생성, pytest 설정과 기본 패키지 구성 추가 |
| `653e88b` | Selenium 웹 테스트를 Playwright Page Object와 pytest 테스트로 전환 |
| `6230a97` | headed 병렬 Playwright 테스트 안정화, locator/입력 처리/생년월일 케이스 보정 |

## 주의 사항

- 테스트는 실제 Google 회원가입 화면을 대상으로 하므로 장기적으로 안정적인 mock 테스트가 아닙니다.
- Google의 UI 문구, DOM 구조, CAPTCHA/전화번호 인증 정책이 바뀌면 locator나 기대 문구를 수정해야 할 수 있습니다.
- 테스트 데이터에 실제 개인정보나 실제로 사용할 계정 정보를 넣지 않는 것이 좋습니다.
- 전체 테스트는 외부 서비스와 브라우저를 사용하므로 실행 시간이 길고, 네트워크 상태에 따라 결과가 달라질 수 있습니다.
