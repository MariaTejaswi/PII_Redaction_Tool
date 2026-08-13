import os
import uuid
from flask import Flask, request, send_file, jsonify
from flask_cors import CORS
from docx import Document

from detector import PIIDetector
from replacer import PIIReplacer


app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
OUTPUT_FOLDER = "output"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def replace_text(text, entities, replacer):

    entities = sorted(
        entities,
        key=lambda x: x["start"],
        reverse=True
    )

    for entity in entities:

        replacement = replacer.get_replacement(
            entity["text"],
            entity["type"]
        )

        text = (
            text[:entity["start"]]
            + replacement
            + text[entity["end"]:]
        )

    return text


def process_paragraph(paragraph, detector, replacer):

    text = paragraph.text

    if not text.strip():
        return

    entities = detector.detect(text)

    # DEBUG: Print detected entities in terminal
    if entities:
        print("\n" + "=" * 70)
        print("TEXT:")
        print(text[:300])

        print("\nDETECTED ENTITIES:")

        for entity in entities:
            print(
                f'{entity["type"]} => {repr(entity["text"])}'
            )

        print("=" * 70)

        paragraph.text = replace_text(
            text,
            entities,
            replacer
        )


def process_table(table, detector, replacer):

    for row in table.rows:
        for cell in row.cells:

            for paragraph in cell.paragraphs:
                process_paragraph(
                    paragraph,
                    detector,
                    replacer
                )

            # Handle nested tables
            for nested_table in cell.tables:
                process_table(
                    nested_table,
                    detector,
                    replacer
                )


@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "PII Redaction API is running"
    })


@app.route("/redact", methods=["POST"])
def redact():

    if "file" not in request.files:
        return jsonify({
            "error": "No file uploaded"
        }), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({
            "error": "No file selected"
        }), 400

    if not file.filename.lower().endswith(".docx"):
        return jsonify({
            "error": "Only DOCX files are supported"
        }), 400

    unique_id = str(uuid.uuid4())

    input_path = os.path.join(
        UPLOAD_FOLDER,
        unique_id + "_input.docx"
    )

    output_path = os.path.join(
        OUTPUT_FOLDER,
        unique_id + "_redacted.docx"
    )

    file.save(input_path)

    try:

        print("\nProcessing document...")
        print("Uploaded file:", file.filename)

        detector = PIIDetector()
        replacer = PIIReplacer()

        document = Document(input_path)

        # Process normal paragraphs
        for paragraph in document.paragraphs:
            process_paragraph(
                paragraph,
                detector,
                replacer
            )

        # Process tables
        for table in document.tables:
            process_table(
                table,
                detector,
                replacer
            )

        document.save(output_path)

        print("\nRedaction completed successfully!")
        print("Unique replacements:", len(replacer.mapping))

        return send_file(
            output_path,
            as_attachment=True,
            download_name="Redacted_Document.docx",
            mimetype=(
                "application/vnd.openxmlformats-officedocument."
                "wordprocessingml.document"
            )
        )

    except Exception as e:

        print("\nERROR:", str(e))

        return jsonify({
            "error": str(e)
        }), 500

    finally:

        if os.path.exists(input_path):
            os.remove(input_path)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )