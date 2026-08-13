import re
from known_pii import KNOWN_PERSONS, KNOWN_COMPANIES


class PIIDetector:

    def __init__(self):

        self.patterns = {

            "EMAIL": re.compile(
                r"\b[A-Za-z0-9._%+-]+@"
                r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
            ),

            "PHONE": re.compile(
                r"(?<!\w)"
                r"(?:\+\s?91[\s-]?)?"
                r"[6-9]\d{4}[\s-]?\d{5}"
                r"(?!\w)"
            ),

            "IP_ADDRESS": re.compile(
                r"\b"
                r"(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}"
                r"(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)"
                r"\b"
            ),

            "SSN": re.compile(
                r"\b\d{3}-\d{2}-\d{4}\b"
            ),

            "CREDIT_CARD": re.compile(
                r"\b(?:\d{4}[- ]?){3}\d{4}\b"
            )
        }

        # DOB only when explicitly mentioned
        self.dob_pattern = re.compile(
            r"\b(?:Date of Birth|DOB|D\.O\.B\.)"
            r"\s*[:\-]?\s*"
            r"("
            r"(?:0?[1-9]|[12]\d|3[01])[-/]"
            r"(?:0?[1-9]|1[0-2])[-/](?:19|20)\d{2}"
            r")",
            re.IGNORECASE
        )

        # Address only when preceded by strong address context
        self.address_patterns = [

            re.compile(
                r"(?i)"
                r"(?:Registered Office of our Company)"
                r"\s*\n?"
                r"(.{15,400})"
            ),

            re.compile(
                r"(?i)"
                r"(?:Corporate Office of our Company)"
                r"\s*\n?"
                r"(.{15,400})"
            ),

            re.compile(
                r"(?i)"
                r"(?:Address|Registered Address|Office Address|"
                r"Mailing Address|Correspondence Address)"
                r"\s*:\s*"
                r"([^\n]{15,250})"
            )
        ]

    def add_entity(self, entities, value, entity_type, start, end):

        value = value.strip()

        if not value:
            return

        entities.append({
            "text": value,
            "type": entity_type,
            "start": start,
            "end": end
        })

    def detect(self, text):

        entities = []

        # ---------------------------------------
        # 1. HIGH-CONFIDENCE STRUCTURED PII
        # ---------------------------------------

        for entity_type, pattern in self.patterns.items():

            for match in pattern.finditer(text):

                self.add_entity(
                    entities,
                    match.group(),
                    entity_type,
                    match.start(),
                    match.end()
                )

        # ---------------------------------------
        # 2. DATE OF BIRTH
        # Only after DOB label
        # ---------------------------------------

        for match in self.dob_pattern.finditer(text):

            self.add_entity(
                entities,
                match.group(1),
                "DOB",
                match.start(1),
                match.end(1)
            )

        # ---------------------------------------
        # 3. CONFIRMED PERSON NAMES
        # Exact matching only
        # ---------------------------------------

        for person in KNOWN_PERSONS:

            pattern = re.compile(
                r"(?<![A-Za-z])"
                + re.escape(person)
                + r"(?![A-Za-z])"
            )

            for match in pattern.finditer(text):

                self.add_entity(
                    entities,
                    person,
                    "PERSON",
                    match.start(),
                    match.end()
                )

        # ---------------------------------------
        # 4. CONFIRMED COMPANY NAMES
        # Exact matching only
        # ---------------------------------------

        for company in KNOWN_COMPANIES:

            pattern = re.compile(
                r"(?<![A-Za-z])"
                + re.escape(company)
                + r"(?![A-Za-z])"
            )

            for match in pattern.finditer(text):

                self.add_entity(
                    entities,
                    company,
                    "COMPANY",
                    match.start(),
                    match.end()
                )

        # ---------------------------------------
        # 5. ADDRESS DETECTION
        # Conservative context-based detection
        # ---------------------------------------

        for pattern in self.address_patterns:

            for match in pattern.finditer(text):

                value = match.group(1).strip()

                # Don't accidentally redact huge paragraphs
                if 15 <= len(value) <= 400:

                    self.add_entity(
                        entities,
                        value,
                        "ADDRESS",
                        match.start(1),
                        match.end(1)
                    )

        return self.remove_overlaps(entities)


    def remove_overlaps(self, entities):

        # Longer entities first if same start position
        entities.sort(
            key=lambda x: (
                x["start"],
                -(x["end"] - x["start"])
            )
        )

        result = []
        occupied = set()

        for entity in entities:

            positions = set(
                range(entity["start"], entity["end"])
            )

            if not occupied.intersection(positions):

                result.append(entity)
                occupied.update(positions)

        return result