"""
PDF 텍스트 추출 프로그램
repository/pdfs 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.
"""

import os
import sys
from pathlib import Path
import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_path):
    """
    PDF 파일에서 텍스트를 추출합니다.
    
    Args:
        pdf_path: PDF 파일 경로
        
    Returns:
        추출된 텍스트 문자열
    """
    try:
        doc = fitz.open(pdf_path)
        text = ""
        
        for page_num in range(len(doc)):
            page = doc[page_num]
            text += f"\n--- 페이지 {page_num + 1} ---\n"
            text += page.get_text()
        
        doc.close()
        return text
    except Exception as e:
        return f"오류 발생: {str(e)}"

def extract_all_pdfs(pdfs_dir):
    """
    지정된 디렉토리의 모든 PDF 파일에서 텍스트를 추출합니다.
    
    Args:
        pdfs_dir: PDF 파일들이 있는 디렉토리 경로
    """
    pdfs_dir = Path(pdfs_dir)
    
    if not pdfs_dir.exists():
        print(f"오류: 디렉토리를 찾을 수 없습니다: {pdfs_dir}")
        return
    
    # PDF 파일 찾기
    pdf_files = list(pdfs_dir.glob("*.pdf"))
    
    if not pdf_files:
        print(f"오류: {pdfs_dir}에 PDF 파일이 없습니다.")
        return
    
    print(f"총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.\n")
    
    # 출력 디렉토리 생성
    output_dir = pdfs_dir.parent / "extracted_texts"
    output_dir.mkdir(exist_ok=True)
    
    # 각 PDF 파일 처리
    for pdf_file in pdf_files:
        print(f"처리 중: {pdf_file.name}...")
        
        # 텍스트 추출
        text = extract_text_from_pdf(pdf_file)
        
        # 텍스트 파일로 저장
        output_file = output_dir / f"{pdf_file.stem}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"원본 파일: {pdf_file.name}\n")
            f.write("=" * 80 + "\n\n")
            f.write(text)
        
        print(f"  ✓ 저장 완료: {output_file}")
    
    print(f"\n모든 텍스트가 {output_dir} 폴더에 저장되었습니다.")

def main():
    """메인 함수"""
    # 기본 경로 설정
    script_dir = Path(__file__).parent
    pdfs_dir = script_dir / "repository" / "pdfs"
    
    # 커맨드라인 인자로 경로 지정 가능
    if len(sys.argv) > 1:
        pdfs_dir = Path(sys.argv[1])
    
    extract_all_pdfs(pdfs_dir)

if __name__ == "__main__":
    main()

