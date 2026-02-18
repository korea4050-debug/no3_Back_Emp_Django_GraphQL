# CursorReadME — 프로젝트 구조 설계

> **no3_Back_Emp_Django_GraphQL** — Django + GraphQL 기반 직원(Employee) 관리 백엔드

---

## 1. 프로젝트 개요

| 항목 | 내용 |
|------|------|
| **목적** | GraphQL 스타일 API로 직원(Employee) CRUD 제공 |
| **스택** | Django 6.x, Strawberry GraphQL, MongoDB(MongoEngine) / PostgreSQL 선택 가능 |
| **API 스타일** | 단일 엔드포인트 `/app/graphql/` 기반 GraphQL |

---

## 2. 디렉터리 구조

```
no3_Back_Emp_Django_GraphQL/
├── config/                 # Django 프로젝트 설정 (프로젝트 루트)
│   ├── __init__.py         # 앱 로드 시 MongoDB 연결 초기화
│   ├── settings.py         # 전역 설정 (DB, CORS, 미들웨어, 앱 등)
│   ├── urls.py             # 루트 URL 라우팅 (admin, app 하위 포함)
│   ├── asgi.py             # ASGI 진입점
│   └── wsgi.py             # WSGI 진입점
│
├── emp/                    # 직원(Employee) 앱
│   ├── __init__.py
│   ├── apps.py             # 앱 메타데이터
│   ├── models.py           # 도메인 모델 (MongoEngine Document)
│   ├── schema.py           # GraphQL 타입·Query·Mutation·Schema 정의
│   ├── urls.py             # /app/ 하위 URL (GraphQL 엔드포인트)
│   ├── views.py            # (현재 미사용, REST 대비)
│   ├── admin.py            # Django Admin 등록
│   └── tests.py            # 테스트
│
├── manage.py               # Django CLI 진입점
├── requirements.txt        # Python 의존성
├── .env                    # 환경 변수 (DB 등, Git 제외)
├── README.md               # 실행/설정 가이드
└── CursorReadME.md         # 본 문서 (구조 설계)
```

---

## 3. 아키텍처 설계

### 3.1 레이어 구성

```
┌─────────────────────────────────────────────────────────────────┐
│                        Client (브라우저/앱)                       │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  Django (config)                                                 │
│  · Middleware (CORS, Security, Session, CSRF, Auth, Messages)   │
│  · ROOT_URLCONF → config.urls                                   │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  URL 라우팅                                                      │
│  · /admin/        → Django Admin                                │
│  · /app/*         → include(emp.urls)                            │
│    └ /app/graphql/ → GraphQL 엔드포인트                          │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  GraphQL 레이어 (emp)                                            │
│  · Strawberry GraphQLView (CSRF exempt)                          │
│  · schema = strawberry.Schema(query=Query, mutation=Mutation)    │
└─────────────────────────────────────────────────────────────────┘
                                    │
                    ┌───────────────┴───────────────┐
                    ▼                               ▼
┌─────────────────────────────┐   ┌─────────────────────────────┐
│  Query (읽기)                │   │  Mutation (쓰기)             │
│  · employees                 │   │  · createEmployee           │
│                              │   │  · updateEmployee            │
│                              │   │  · deleteEmployee            │
└─────────────────────────────┘   └─────────────────────────────┘
                    │                               │
                    └───────────────┬───────────────┘
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  emp.schema (타입·리졸버)                                         │
│  · Employee (출력 타입), EmployeeInput (입력 타입)               │
│  · Model → GraphQL 타입 변환 로직 포함                            │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  데이터 접근 (emp.models)                                        │
│  · EmployeeModel (MongoEngine Document)                          │
│  · .objects.all(), .get(pk=id), .save(), .delete()               │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│  DB (현재: MongoDB / 선택: PostgreSQL)                           │
└─────────────────────────────────────────────────────────────────┘
```

### 3.2 요청 흐름 (GraphQL 예시)

1. **클라이언트** → `POST /app/graphql/` (Content-Type: application/json)
2. **Django** → CORS·CSRF 등 미들웨어 통과 후 `config.urls` → `emp.urls`
3. **emp.urls** → `path("graphql/", ...)` 매칭 → `GraphQLView.as_view(schema=schema)`
4. **Strawberry** → 요청 body의 `query`/`mutation` 파싱 후 해당 필드 리졸버 실행
5. **리졸버** (emp.schema) → `EmployeeModel` CRUD 호출
6. **MongoEngine** → MongoDB에 쿼리/저장/삭제
7. **응답** → GraphQL 결과 JSON으로 반환

---

## 4. GraphQL 스키마 설계

### 4.1 타입 정의

| GraphQL 타입 | 용도 | 정의 위치 |
|--------------|------|-----------|
| `Employee` | 조회/반환용 출력 타입 | `emp.schema.Employee` |
| `EmployeeInput` | 생성/수정 시 입력 타입 | `emp.schema.EmployeeInput` |

**Employee (출력)**

| 필드 | 타입 | 설명 |
|------|------|------|
| id | ID (str) | 문서 식별자 (MongoDB ObjectId 문자열) |
| name | String | 이름 |
| age | Int | 나이 |
| job | String | 직무 |
| language | String | 사용 언어 |
| pay | Int | 급여 |

**EmployeeInput (입력)**  
- `name`, `age`, `job`, `language`, `pay` (id 없음, 생성 시 사용; 수정 시에는 id 별도 인자)

### 4.2 Query

| 필드 | 인자 | 반환 | 설명 |
|------|------|------|------|
| employees | 없음 | [Employee] | 전체 직원 목록 조회 |

### 4.3 Mutation

| 필드 | 인자 | 반환 | 설명 |
|------|------|------|------|
| createEmployee | input: EmployeeInput | Employee | 직원 생성 |
| updateEmployee | id: ID, input: EmployeeInput | Employee | 직원 수정 |
| deleteEmployee | id: ID | Boolean | 직원 삭제 |

### 4.4 예시 쿼리/뮤테이션

**조회**

```graphql
query {
  employees {
    id
    name
    age
    job
    language
    pay
  }
}
```

**생성**

```graphql
mutation {
  createEmployee(input: {
    name: "홍길동"
    age: 30
    job: "개발자"
    language: "Python"
    pay: 5000
  }) {
    id
    name
  }
}
```

**수정**

```graphql
mutation {
  updateEmployee(id: "<id>", input: {
    name: "홍길동"
    age: 31
    job: "시니어 개발자"
    language: "Python"
    pay: 6000
  }) {
    id
    name
    pay
  }
}
```

**삭제**

```graphql
mutation {
  deleteEmployee(id: "<id>")
}
```

---

## 5. 주요 파일별 역할

| 파일 | 역할 |
|------|------|
| **config/__init__.py** | 앱 로드 시 `dotenv` 로드 후 MongoEngine `connect()` 호출. MongoDB 사용 시 필수. |
| **config/settings.py** | `INSTALLED_APPS`, `MIDDLEWARE`, `ROOT_URLCONF`, `DATABASES`(주석), `CORS_*`, 정적파일, i18n 등. |
| **config/urls.py** | 루트 라우팅: `admin/`, `app/` → emp 앱. |
| **emp/models.py** | `EmployeeModel` (MongoEngine Document). name, age, job, language, pay. |
| **emp/schema.py** | Strawberry 타입(Employee, EmployeeInput), Query(employees), Mutation(create/update/delete), `schema` 인스턴스. |
| **emp/urls.py** | `graphql/` → `GraphQLView`(schema), CSRF exempt. |
| **manage.py** | Django CLI (`runserver`, `migrate`, `createsuperuser` 등). |

---

## 6. 데이터 모델 (도메인)

**EmployeeModel (MongoEngine)**

| 필드 | 타입 | 제약 |
|------|------|------|
| id | ObjectId | 자동 생성 (GraphQL에서는 str로 노출) |
| name | StringField | max_length=100 |
| age | IntField | - |
| job | StringField | max_length=100 |
| language | StringField | max_length=100 |
| pay | IntField | - |

- **DB 선택**: `config/__init__.py`에서 MongoDB 연결 시 → MongoEngine 사용.  
- PostgreSQL 사용 시: `config/__init__.py`의 `connect()` 제거/대체하고, `settings.DATABASES` 활성화 후 Django ORM 모델로 전환 필요 (현재 모델은 MongoEngine 전용).

---

## 7. 환경 및 설정 요약

- **.env**: `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` (MongoDB용).
- **CORS**: `settings.CORS_ALLOWED_ORIGINS`에 `http://localhost:3000` 등 프론트 오리진 등록.
- **GraphQL 엔드포인트**: `http://<host>:<port>/app/graphql/` (예: 로컬 `http://127.0.0.1:8000/app/graphql/`).

---

## 8. 확장 시 구조 가이드

- **새 앱 추가**: `python manage.py startapp <app_name>` 후 `config.settings.INSTALLED_APPS`와 `config.urls`에 등록.
- **GraphQL 확장**:  
  - 같은 `schema`에 Query/Mutation 필드 추가하거나,  
  - 타입/리졸버를 `emp.schema`에 두거나 별도 모듈로 분리 후 `strawberry.Schema(query=..., mutation=...)`에 합침.
- **인증/권한**: Strawberry Django 미들웨어 또는 리졸버 컨텍스트에서 `request.user` 검사 후 권한 없는 경우 예외 처리.
- **테스트**: `emp/tests.py`에 GraphQL 쿼리/뮤테이션 호출 테스트 추가 권장 (Strawberry 테스트 유틸 또는 `client.post('/app/graphql/', ...)`).

---

## 9. Cursor 활용 시 참고

- **편집 집중 파일**: `emp/schema.py`, `emp/models.py`, `config/settings.py`, `emp/urls.py`.
- **스키마 변경 시**: 타입/필드 추가·수정은 `schema.py`; DB 스키마 변경 시 MongoDB는 문서형이라 모델 필드만 반영하면 되고, PostgreSQL 전환 시에는 `makemigrations` / `migrate` 필요.
- **API 확인**: GraphQL Playground 또는 Postman 등으로 `POST /app/graphql/` 호출 시 본 문서 4.4 예시로 동작 검증 가능.

이 문서는 프로젝트 구조와 설계를 Cursor에서 작업할 때 참고하기 위한 상세 설계서입니다.
