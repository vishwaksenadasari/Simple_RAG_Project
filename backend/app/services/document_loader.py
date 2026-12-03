import pymupdf
def extract_text_from_pdf(file_path: str):
    """
        Extract Text from a pdf page by page
    """
    doc=pymupdf.open(file_path)
    pages=[]

    for page_number, page in enumerate(doc):
        text= page.get_text("text")

        if not text.strip():
            print(f"Applying ocr on page {page_number+1}")
            text_page=page.get_textpage_ocr(
                language="eng",
                dpi=300,
                full=True
            )
            text= page.get_text("text",textpage=text_page)
        pages.append({
                "page_number":page_number+1,
                "text":text.strip()
        })
    doc.close()

    return pages