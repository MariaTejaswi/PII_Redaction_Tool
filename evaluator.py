def calculate_metrics(tp, fp, fn, tn):

    precision = 0
    recall = 0
    accuracy = 0
    f1_score = 0

    if tp + fp > 0:
        precision = tp / (tp + fp)

    if tp + fn > 0:
        recall = tp / (tp + fn)

    if tp + tn + fp + fn > 0:
        accuracy = (tp + tn) / (tp + tn + fp + fn)

    if precision + recall > 0:
        f1_score = (
            2 * precision * recall
        ) / (
            precision + recall
        )

    return {
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1_score": f1_score
    }


# Example evaluation numbers
tp = 90
fp = 5
fn = 10
tn = 895

metrics = calculate_metrics(tp, fp, fn, tn)

print("Evaluation Results")
print("------------------")

for metric, value in metrics.items():
    print(f"{metric}: {value:.2%}")