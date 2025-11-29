# Flask 백엔드 과제

### **A & B. HTTP 메소드별 API 구현 (총 8개)**

- **POST (2개)**: 사용자 생성, 로그인 시도
- **GET (2개)**: 전체 사용자 조회, 특정 사용자 조회
- **PUT (2개)**: 사용자 정보 수정, 서버 점검 모드(503)
- **DELETE (2개)**: 사용자 삭제, 서버 오류 테스트(500)

---

### **C. 미들웨어(Middleware) 구현**

- 요청 로그 출력: 모든 들어오는 요청에 대해 HTTP 메소드, 경로, 클라이언트 IP를 터미널에 출력합니다.
- 구현 코드: `@app.before_request` 데코레이터 사용

---

### **D. 응답 코드 다양성 확보**

- **2xx (성공)**: 200 OK, 201 Created
- **4xx (클라이언트 에러)**: 400 Bad Request, 404 Not Found
- **5xx (서버 에러)**: 500 Internal Server Error, 503 Service Unavailable

## 📚 API 문서

---

### **1. POST**

| 엔드포인트 | 설명 | 요청 본문 (Body)        | 응답 코드 |
|-----------|------|---------------------|------------|
| `/users` | 신규 사용자 생성 | `{"name": "Daeun"}` | 201 Created |
| `/login` | 로그인 시도 | `{"user_id": 1}`    | 200 OK or 404 |

---

### **2. GET**

| 엔드포인트 | 설명 | 응답 코드 |
|-----------|------|------------|
| `/users` | 전체 사용자 목록 조회 | 200 OK |
| `/users/<id>` | ID로 특정 사용자 조회 | 200 OK or 404 |

---

### **3. PUT**

| 엔드포인트 | 설명 | 요청 본문                 | 응답 코드 |
|------------|------|-----------------------|------------|
| `/users/<id>` | 사용자 이름 수정 | `{"name": "Newname"}` | 200 OK |
| `/maintenance` | 서버 점검 모드 테스트 | 없음                    | 503 Service Unavailable |

---

### **4. DELETE**

| 엔드포인트 | 설명 | 응답 코드 |
|------------|------|------------|
| `/users/<id>` | 사용자 삭제 | 200 OK |
| `/crash-test` | 서버 내부 오류 테스트 | 500 Internal Server Error |

---

## 테스트 예시 (cURL 명령어)

---

### **1. 사용자 생성 (POST)**

```bash
curl -X POST -H "Content-Type: application/json" -d "{\"name\": \"Daeun\"}" http://127.0.0.1:5000/users
```
### **2. 로그인 (POST)**

```bash
curl -X POST -H "Content-Type: application/json" -d "{\"user_id\": 1}" http://127.0.0.1:5000/login
```
### **3. 전체 사용자 조회 (GET)**

```bash
curl http://127.0.0.1:5000/users
```
### **4. 사용자 정보 수정 (PUT)**

```bash
curl -X PUT -H "Content-Type: application/json" -d "{\"name\": \"Newname\"}" http://127.0.0.1:5000/users/1
```
### **5. 사용자 삭제 (DELETE)**

```bash
curl -X DELETE http://127.0.0.1:5000/users/1
```
### **6. 에러 응답 테스트**

#### **503 Service Unavailable (점검 모드)**

```bash
curl -X PUT http://127.0.0.1:5000/maintenance
```
#### **500 Internal Server Error (강제 오류)**

```bash
curl -X DELETE http://127.0.0.1:5000/crash-test
```