"""Rule-of-thumb service selector for learning; verify current AWS capabilities."""
def recommend(use_case: str) -> str:
    key = use_case.strip().lower()
    rules = [
        (("chat", "summar", "generation", "reason"), "Evaluate Amazon Bedrock foundation models."),
        (("train", "custom model", "forecast", "predict"), "Evaluate Amazon SageMaker AI."),
        (("image", "video", "face", "object"), "Evaluate Amazon Rekognition or a suitable SageMaker solution."),
        (("document", "invoice", "form", "ocr"), "Evaluate Amazon Textract."),
        (("speech", "audio", "transcribe"), "Evaluate Amazon Transcribe; for generated speech evaluate Amazon Polly."),
        (("translate", "language translation"), "Evaluate Amazon Translate."),
        (("sentiment", "entities", "text analytics"), "Evaluate Amazon Comprehend.")
    ]
    for keywords, recommendation in rules:
        if any(word in key for word in keywords):
            return recommendation
    return "Clarify the task, data type, latency, accuracy, governance and cost requirements before selecting a service."

if __name__ == "__main__":
    while True:
        try:
            task = input("Describe the AI use case (or 'quit'): ")
        except EOFError:
            break
        if task.strip().lower() in {"quit", "exit"}:
            break
        print(recommend(task))
