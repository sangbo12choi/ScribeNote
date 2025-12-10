# ScribeNote - PDF 텍스트 추출 프로그램

`repository/pdfs` 폴더에 있는 모든 PDF 파일에서 텍스트를 자동으로 추출하는 Python 프로그램입니다.

## 📋 프로젝트 개요

이 프로젝트는 논문 및 문서 PDF 파일에서 텍스트를 추출하여 텍스트 파일로 저장하는 자동화 도구입니다. PyMuPDF 라이브러리를 사용하여 빠르고 정확하게 PDF 텍스트를 추출합니다.

## ✨ 주요 기능

- 📄 **자동 PDF 검색**: 지정된 폴더의 모든 PDF 파일을 자동으로 찾아 처리
- 📑 **페이지별 추출**: 각 페이지의 텍스트를 구분하여 추출
- 💾 **자동 저장**: 추출된 텍스트를 체계적으로 텍스트 파일로 저장
- 🔄 **유연한 경로**: 기본 경로 또는 커스텀 경로 지정 가능
- 🌐 **다국어 지원**: UTF-8 인코딩으로 한글 및 다양한 문자 지원
- ⚡ **빠른 처리**: PyMuPDF를 사용한 효율적인 텍스트 추출

## 🚀 빠른 시작

### 1. 설치

```bash
# 필요한 패키지 설치
pip install -r requirements.txt
```

### 2. 실행

```bash
# 기본 사용법 (repository/pdfs 폴더의 모든 PDF 처리)
python extract_pdf_text.py

# 다른 폴더 지정
python extract_pdf_text.py "경로/PDF폴더"
```

### 3. 결과 확인

추출된 텍스트는 `repository/extracted_texts` 폴더에 저장됩니다.

## 📁 프로젝트 구조

```
ScribeNote/
├── extract_pdf_text.py          # 메인 프로그램
├── requirements.txt              # 의존성 파일
├── README.md                     # 프로젝트 설명서 (본 파일)
├── Report/                       # 작업 보고서
│   ├── work_report.md
│   └── 작업_보고서.md
└── repository/
    ├── pdfs/                     # 원본 PDF 파일들
    │   ├── Attention Is All You Need-1706.03762v7.pdf
    │   ├── Efficient Estimation of Word Representations in-1301.3781v3.pdf
    │   ├── Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.pdf
    │   ├── Training language models to follow instructions-2203.02155v1.pdf
    │   └── Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf
    └── extracted_texts/          # 추출된 텍스트 파일들 (자동 생성)
        └── *.txt
```

## 🔧 사용 방법

### 기본 사용법

프로그램을 실행하면 `repository/pdfs` 폴더의 모든 PDF 파일을 자동으로 처리합니다.

```bash
python extract_pdf_text.py
```

**실행 결과 예시:**
```
총 5개의 PDF 파일을 찾았습니다.

처리 중: Attention Is All You Need-1706.03762v7.pdf...
  ✓ 저장 완료: repository\extracted_texts\Attention Is All You Need-1706.03762v7.txt
처리 중: Efficient Estimation of Word Representations in-1301.3781v3.pdf...
  ✓ 저장 완료: repository\extracted_texts\Efficient Estimation of Word Representations in-1301.3781v3.txt
...

모든 텍스트가 repository\extracted_texts 폴더에 저장되었습니다.
```

### 커스텀 경로 지정

다른 폴더의 PDF 파일을 처리하려면 경로를 인자로 전달합니다.

```bash
python extract_pdf_text.py "C:\Documents\PDFs"
```

## 📦 의존성

- **Python**: 3.7 이상
- **PyMuPDF**: >=1.23.0

## 📝 출력 형식

각 PDF 파일에서 추출된 텍스트는 다음과 같은 형식으로 저장됩니다:

```
원본 파일: Attention Is All You Need-1706.03762v7.pdf
================================================================================

--- 페이지 1 ---
[페이지 1의 텍스트 내용]

--- 페이지 2 ---
[페이지 2의 텍스트 내용]

...
```

## 🎯 처리 대상 파일

현재 `repository/pdfs` 폴더에 있는 PDF 파일:

1. Attention Is All You Need (Transformer 논문)
2. Efficient Estimation of Word Representations (Word2Vec 논문)
3. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks (RAG 논문)
4. Training language models to follow instructions (InstructGPT 논문)
5. Universal Language Model Fine-tuning for Text Classification (ULMFiT 논문)

## 💡 주요 특징

- **자동화**: 폴더 내 모든 PDF 파일을 한 번에 처리
- **사용자 친화적**: 명확한 진행 상황 메시지 제공
- **안정성**: 예외 처리 및 오류 메시지 포함
- **유연성**: 다양한 경로 설정 지원
- **효율성**: 빠른 텍스트 추출 속도

## 🛠️ 기술 스택

- **Python 3.7+**: 프로그래밍 언어
- **PyMuPDF (fitz)**: PDF 처리 라이브러리
- **pathlib**: 경로 처리

## 📚 추가 정보

더 자세한 작업 내용은 `Report/` 폴더의 보고서를 참고하세요.

- `Report/작업_보고서.md`: 상세 작업 보고서 (한글)
- `Report/work_report.md`: 작업 보고서 (영문)

## ⚠️ 주의사항

- 출력 디렉토리(`repository/extracted_texts`)에 쓰기 권한이 필요합니다.
- 대용량 PDF 파일 처리 시 메모리 사용량에 주의하세요.
- 모든 텍스트 파일은 UTF-8 인코딩으로 저장됩니다.

## 🔮 향후 개선 계획

- [ ] 진행률 바 및 예상 소요 시간 표시
- [ ] 텍스트 전처리 기능 (공백 제거, 정규화)
- [ ] 다양한 출력 형식 지원 (JSON, CSV)
- [ ] PDF 메타데이터 추출
- [ ] 병렬 처리로 성능 향상
- [ ] GUI 인터페이스 제공

## 📄 라이선스

이 프로젝트는 개인 사용 목적으로 개발되었습니다.

---

**작성일**: 2025년 12월 10일  
**버전**: 1.0
