import pdfplumber
import pytesseract
from PIL import Image
import tempfile

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def extract_text_from_file(uploaded_file):

    file_type = uploaded_file.type

    if file_type == "application/pdf":

        with tempfile.NamedTemporaryFile(delete=False) as tmp:

            tmp.write(uploaded_file.read())

            text = ""

            with pdfplumber.open(tmp.name) as pdf:

                for page in pdf.pages:
                    text += page.extract_text() or ""

            return text

    else:

        image = Image.open(uploaded_file)

        text = pytesseract.image_to_string(image)

        return text