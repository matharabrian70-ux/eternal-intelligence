import io
import zipfile
import xml.etree.ElementTree as ET

from eternal import UPLOAD_MAX_BYTES, _extract_attachment_text


def test_text_upload_extracts_utf8_content():
    text, status = _extract_attachment_text("notes.md", "ETERNAL research notes".encode())
    assert text == "ETERNAL research notes"
    assert status == "text_extracted"


def test_html_upload_removes_markup_and_script_content():
    source = b"<html><script>ignore me</script><body><h1>Evidence</h1><p>Primary source</p></body></html>"
    text, status = _extract_attachment_text("paper.html", source)
    assert "Evidence" in text and "Primary source" in text
    assert "ignore me" not in text
    assert status == "text_extracted"


def test_docx_upload_extracts_paragraphs():
    doc = ET.Element("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}document")
    body = ET.SubElement(doc, "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}body")
    paragraph = ET.SubElement(body, "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p")
    run = ET.SubElement(paragraph, "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}r")
    node = ET.SubElement(run, "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t")
    node.text = "A tested statement."
    package = io.BytesIO()
    with zipfile.ZipFile(package, "w") as archive:
        archive.writestr("word/document.xml", ET.tostring(doc, encoding="utf-8"))
    text, status = _extract_attachment_text("sample.docx", package.getvalue())
    assert text == "A tested statement."
    assert status == "docx_text_extracted"


def test_image_upload_is_stored_but_not_misrepresented_as_read():
    text, status = _extract_attachment_text("diagram.png", b"not-a-real-image")
    assert text == ""
    assert status == "image_stored_vision_review_required"


def test_upload_limit_is_five_megabytes():
    assert UPLOAD_MAX_BYTES == 5 * 1024 * 1024