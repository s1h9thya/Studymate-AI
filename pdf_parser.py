import fitz  # PyMuPDF

def extract_chunks(uploaded_files):
    all_chunks = []

    for uploaded_file in uploaded_files:
        # Read file as bytes
        pdf_bytes = uploaded_file.read()
        doc = fitz.open(stream=pdf_bytes, filetype="pdf")

        for page in doc:
            text = page.get_text().strip()
            if text:
                # Optional: break long text into smaller chunks
                chunks = [text[i:i+500] for i in range(0, len(text), 500)]
                for chunk in chunks:
                    all_chunks.append({'text': chunk})

        doc.close()

    return all_chunks
