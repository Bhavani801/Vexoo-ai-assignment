-------------------------------
# PART 1: DOCUMENT INGESTION SYSTEM
# -------------------------------

class DocumentIngestion:

    def __init__(self):
        self.pyramid = []

    # Sliding window
    def sliding_window(self, text, window_size=2000, overlap=500):
        chunks = []
        start = 0
        while start < len(text):
            chunk = text[start:start + window_size]
            chunks.append(chunk)
            start += (window_size - overlap)
        return chunks

    # Placeholder summary
    def summarize(self, text):
        sentences = text.split('.')
        return '.'.join(sentences[:2])

    # Rule-based category
    def categorize(self, text):
        text = text.lower()
        if "math" in text:
            return "Math"
        elif "legal" in text:
            return "Legal"
        elif "ai" in text:
            return "AI"
        return "General"

    # Keyword extraction
    def extract_keywords(self, text):
        words = text.split()
        return list(set(words[:10]))

    # Build pyramid
    def build_pyramid(self, chunk):
        return {
            "raw": chunk,
            "summary": self.summarize(chunk),
            "category": self.categorize(chunk),
            "keywords": self.extract_keywords(chunk)
        }

    # Ingest document
    def ingest(self, text):
        chunks = self.sliding_window(text)
        self.pyramid = [self.build_pyramid(c) for c in chunks]

    # Retrieval
    def retrieve(self, query):
        best = None
        max_score = 0

        for item in self.pyramid:
            score = 0
            for word in query.lower().split():
                if word in item["raw"].lower():
                    score += 1

            if score > max_score:
                max_score = score
                best = item

        return best


# -------------------------------
# PART 2: SIMPLE GSM8K SIMULATION
# -------------------------------

class SimpleReasoningModel:

    def __init__(self):
        self.memory = {}

    def train(self, data):
        for q, a in data:
            self.memory[q] = a

    def predict(self, question):
        return self.memory.get(question, "Unknown")

    def evaluate(self, test_data):
        correct = 0
        for q, a in test_data:
            if self.predict(q) == a:
                correct += 1
        return correct / len(test_data)


# -------------------------------
# BONUS: ROUTER
# -------------------------------

def reasoning_router(query):
    query = query.lower()
    if any(x in query for x in ["+", "-", "*", "/"]):
        return "Math Module"
    elif "law" in query:
        return "Legal Module"
    else:
        return "General Module"


# -------------------------------
# RUN EXAMPLE
# -------------------------------

if __name__ == "__main__":

    doc = "AI is transforming industries. AI is used in healthcare. Math helps in problem solving."

    system = DocumentIngestion()
    system.ingest(doc)

    result = system.retrieve("AI healthcare")
    print("Retrieved:", result)

    # Model
    train_data = [("2+2", "4"), ("3+5", "8")]
    test_data = [("2+2", "4"), ("3+5", "8")]

    model = SimpleReasoningModel()
    model.train(train_data)

    print("Accuracy:", model.evaluate(test_data))

    print("Routing:", reasoning_router("calculate 2+2"))