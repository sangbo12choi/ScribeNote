# 작업 보고서

## 작업 개요
`repository/pdfs` 폴더에 있는 PDF 파일들의 텍스트를 추출하는 프로그램을 개발했습니다.

## 작업 일시
2025년 12월 10일

## 작업 내용

### 1. PDF 텍스트 추출 프로그램 개발

#### 생성된 파일: `extract_pdf_text.py`

**주요 기능:**
- `repository/pdfs` 폴더의 모든 PDF 파일에서 텍스트 추출
- 각 페이지별로 텍스트 추출 및 페이지 번호 표시
- 추출된 텍스트를 텍스트 파일로 저장

**주요 함수:**

1. **`extract_text_from_pdf(pdf_path)`**
   - 단일 PDF 파일에서 텍스트를 추출하는 함수
   - PyMuPDF (fitz) 라이브러리 사용
   - 각 페이지별로 텍스트를 추출하고 페이지 번호를 표시
   - 오류 발생 시 오류 메시지 반환

2. **`extract_all_pdfs(pdfs_dir)`**
   - 지정된 디렉토리의 모든 PDF 파일을 처리하는 함수
   - PDF 파일 자동 검색
   - 추출된 텍스트를 `repository/extracted_texts` 폴더에 저장
   - 각 파일 처리 상태를 콘솔에 출력

3. **`main()`**
   - 프로그램 진입점
   - 기본 경로: `repository/pdfs`
   - 커맨드라인 인자로 다른 경로 지정 가능

**코드 구조:**
```python
import os
import sys
from pathlib import Path
import fitz  # PyMuPDF
```

### 2. 의존성 관리 파일 생성

#### 생성된 파일: `requirements.txt`

**내용:**
```
PyMuPDF>=1.23.0
```

**설명:**
- PyMuPDF는 PDF 파일 처리를 위한 Python 라이브러리
- 버전 1.23.0 이상 필요

### 3. 사용 설명서 작성

#### 생성된 파일: `README.md`

**포함 내용:**
- 설치 방법
- 사용 방법 (기본 사용법 및 커스텀 경로 지정)
- 출력 파일 위치 및 형식
- 시스템 요구사항

## 처리 대상 PDF 파일

다음 5개의 PDF 파일이 `repository/pdfs` 폴더에 있습니다:

1. `Attention Is All You Need-1706.03762v7.pdf`
2. `Efficient Estimation of Word Representations in-1301.3781v3.pdf`
3. `Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.pdf`
4. `Training language models to follow instructions-2203.02155v1.pdf`
5. `Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf`

## 출력 결과

프로그램 실행 시:
- 각 PDF 파일의 텍스트가 추출되어 `repository/extracted_texts` 폴더에 저장됩니다.
- 파일명 형식: `{원본PDF파일명}.txt`
- 각 텍스트 파일에는 원본 파일명과 페이지별 추출된 텍스트가 포함됩니다.

## 사용 방법

### 1. 패키지 설치
```bash
pip install -r requirements.txt
```

### 2. 프로그램 실행
```bash
python extract_pdf_text.py
```

### 3. 커스텀 경로 지정
```bash
python extract_pdf_text.py "경로/PDF폴더"
```

## 기술 스택

- **Python 3.7+**
- **PyMuPDF (fitz)**: PDF 파일 처리 라이브러리
- **pathlib**: 경로 처리

## 프로그램 특징

1. **자동화**: 폴더 내 모든 PDF 파일을 자동으로 처리
2. **페이지 구분**: 각 페이지별로 텍스트를 구분하여 추출
3. **오류 처리**: 파일 처리 중 오류 발생 시 오류 메시지 출력
4. **유연한 경로**: 기본 경로 또는 커맨드라인 인자로 경로 지정 가능
5. **UTF-8 인코딩**: 한글 및 다양한 문자 지원

## 다음 단계 제안

1. **텍스트 전처리 기능 추가**
   - 불필요한 공백 제거
   - 특수 문자 처리
   - 텍스트 정규화

2. **다양한 출력 형식 지원**
   - JSON 형식
   - CSV 형식
   - 데이터베이스 저장

3. **병렬 처리**
   - 대용량 PDF 파일 처리 시 성능 향상
   - 멀티스레딩 또는 멀티프로세싱 활용

4. **메타데이터 추출**
   - PDF 제목, 저자, 생성일 등 메타데이터 추출

5. **진행 상황 표시**
   - 진행률 바 추가
   - 예상 소요 시간 표시

## 파일 구조

```
ScribeNote/
├── extract_pdf_text.py      # 메인 프로그램
├── requirements.txt          # 의존성 파일
├── README.md                 # 사용 설명서
├── Report/
│   └── work_report.md        # 작업 보고서 (본 파일)
└── repository/
    ├── pdfs/                 # 원본 PDF 파일들
    └── extracted_texts/      # 추출된 텍스트 파일들 (프로그램 실행 시 생성)
```

## 완료 상태

✅ PDF 텍스트 추출 프로그램 개발 완료
✅ 의존성 관리 파일 생성 완료
✅ 사용 설명서 작성 완료
✅ 작업 보고서 작성 완료

