from rag.config import UPLOAD

from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered
from pathlib import Path

converter = PdfConverter(
    artifact_dict=create_model_dict(),
)

# print(text)
# with open(Path(__file__).parent, mode="wb") as f:
#     f.write(image)


def parse_pdf(file_name):
    """
        NOTE : pass .pdf in path name 
        --- this is temp as in prod you will prolly store the pdf in a bucket s3 - rustfs
    """
    rendered = converter(UPLOAD.joinpath(file_name))
    text, _, _ = text_from_rendered(rendered)
    return text