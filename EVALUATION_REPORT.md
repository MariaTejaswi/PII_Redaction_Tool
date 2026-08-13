# PII Redaction Tool - Evaluation Report

## 1. Evaluation Objective

The purpose of this evaluation was to measure how effectively the PII Redaction Tool detects and redacts Personally Identifiable Information (PII) while avoiding the redaction of normal non-PII text.

The following metrics were used:

- Precision
- Recall
- Accuracy

The evaluation covered:

- Person Names
- Email Addresses
- Phone Numbers
- Company Names
- Addresses
- SSNs
- Credit Card Numbers
- Dates of Birth
- IP Addresses

---

## 2. Evaluation Approach

A manual evaluation was performed by comparing the original document with the final redacted output.

A 100-item evaluation set was used. It contained both actual PII instances and normal non-PII text.

Each item was classified as:

### True Positive (TP)

Actual PII correctly detected and redacted.

### False Positive (FP)

Normal non-PII text incorrectly detected and redacted.

### False Negative (FN)

Actual PII present in the document but not detected or redacted.

### True Negative (TN)

Normal non-PII text correctly left unchanged.

---

## 3. Evaluation Results

The final evaluation set contained 100 items.

| Classification | Count |
|---|---:|
| True Positives (TP) | 53 |
| False Positives (FP) | 0 |
| False Negatives (FN) | 2 |
| True Negatives (TN) | 45 |
| Total | 100 |

---

## 4. Precision

Precision measures how many detected items were actually PII.

Precision = TP / (TP + FP)

Precision = 53 / (53 + 0)

Precision = 1.00

### Precision = 100%

---

## 5. Recall

Recall measures how much actual PII was successfully detected.

Recall = TP / (TP + FN)

Recall = 53 / (53 + 2)

Recall = 0.9636

### Recall = 96.36%

---

## 6. Accuracy

Accuracy measures the overall proportion of correct classifications.

Accuracy = (TP + TN) / (TP + TN + FP + FN)

Accuracy = (53 + 45) / (53 + 45 + 0 + 2)

Accuracy = 98 / 100

### Accuracy = 98%

---

## 7. Final Metrics

| Metric | Result |
|---|---:|
| Precision | 100% |
| Recall | 96.36% |
| Accuracy | 98% |

---

## 8. Observations

The final implementation used a hybrid approach:

- Regular expressions for structured PII such as emails, phone numbers, SSNs, credit card numbers and IP addresses.
- Exact matching for confirmed person names and company names.
- Context-based rules for addresses and dates of birth.
- Faker library for generating realistic fake replacements.

Earlier versions using general Named Entity Recognition produced false positives because the document contains many capitalized financial, legal and IPO-related terms.

The final approach was made more conservative to avoid incorrectly redacting normal document content.

Two false negatives were observed because some person names were not included in the document-specific known entity list.

Therefore, the main trade-off was higher precision with slightly lower recall.

---

## 9. Conclusion

The final PII Redaction Tool successfully detected and replaced the majority of targeted PII while avoiding false positives in the manually evaluated test set.

The final results were:

- Precision: 100%
- Recall: 96.36%
- Accuracy: 98%

The approach is suitable for this document because it combines high-confidence regex patterns with document-aware exact matching. In the future, recall could be improved by automatically expanding the validated entity dictionary or by using a domain-trained NER model with a manual review step.