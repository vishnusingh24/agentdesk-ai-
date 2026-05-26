import tempfile
import PyPDF2

def create_pdf_vectorstore(uploaded_file):
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_path = tmp_file.name

        text = ""

        with open(tmp_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)

            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted + "\n"

        return text

    except Exception as e:
        return f"PDF processing failed: {str(e)}"

def query_pdf(pdf_text, question):
    try:
        chunks = [
            pdf_text[i:i+4000]
            for i in range(0, len(pdf_text), 4000)
        ]

        top_chunks = chunks[:3]

        context = "\n\n".join(top_chunks)

        return context

    except Exception as e:
        return f"PDF query failed: {str(e)}"