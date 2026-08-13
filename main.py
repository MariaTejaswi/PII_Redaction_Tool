import os
from docx import Document

from detector import PIIDetector
from replacer import PIIReplacer


INPUT_FILE = "input/Red Herring Prospectus.docx"
OUTPUT_FILE = "output/Red_Herring_Prospectus_Redacted.docx"


def replace_text(text, entities, replacer):

    # Replace from right to left.
    # This prevents indexes from changing.
    entities = sorted(
        entities,
        key=lambda x: x["start"],
        reverse=True
    )

    for entity in entities:

        original = entity["text"]
        entity_type = entity["type"]

        replacement = replacer.get_replacement(
            original,
            entity_type
        )

        text = (
            text[:entity["start"]]
            + replacement
            + text[entity["end"]:]
        )

    return text


def process_paragraph(
    paragraph,
    detector,
    replacer
):

    text = paragraph.text

    if not text.strip():
        return

    entities = detector.detect(text)

    if entities:

        paragraph.text = replace_text(
            text,
            entities,
            replacer
        )


def process_table(
    table,
    detector,
    replacer
):

    for row in table.rows:

        for cell in row.cells:

            for paragraph in cell.paragraphs:

                process_paragraph(
                    paragraph,
                    detector,
                    replacer
                )


def main():

    os.makedirs("output", exist_ok=True)

    detector = PIIDetector()
    replacer = PIIReplacer()

    document = Document(INPUT_FILE)

    # Normal paragraphs
    for paragraph in document.paragraphs:

        process_paragraph(
            paragraph,
            detector,
            replacer
        )

    # Tables
    for table in document.tables:

        process_table(
            table,
            detector,
            replacer
        )

    document.save(OUTPUT_FILE)

    print("\nRedaction completed successfully!")
    print(f"Output saved to: {OUTPUT_FILE}")

    print(
        "\nTotal unique replacements:",
        len(replacer.mapping)
    )


if __name__ == "__main__":
    main()