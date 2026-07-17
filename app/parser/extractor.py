import fitz

from app.parser.models import TextBlock


class PDFExtractor:

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def extract(self):

        doc = fitz.open(self.pdf_path)

        blocks = []

        for page_number, page in enumerate(doc, start=1):

            data = page.get_text("dict")

            for block in data["blocks"]:

                if "lines" not in block:
                    continue

                for line in block["lines"]:

                    text = ""

                    font = ""
                    size = 0

                    for span in line["spans"]:

                        text += span["text"]

                        font = span["font"]
                        size = span["size"]

                    text = text.strip()

                    if not text:
                        continue

                    blocks.append(
                        TextBlock(
                            text=text,
                            page=page_number,
                            font=font,
                            size=size,
                            bbox=block["bbox"],
                        )
                    )

        return blocks