from transformers import pipeline
import re


# Text Cleaning Function
def clean_text(text):
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


# Load Summarization Model
summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn"
)


# Input News Article
article = """
Artificial Intelligence is transforming industries across the world.
Companies are increasingly adopting AI technologies to automate processes,
analyze large amounts of data, and improve customer experiences.
Experts believe AI will continue to play a major role in shaping the future
of technology, healthcare, finance, and transportation.
"""


# Clean Text
clean_article = clean_text(article)

# Generate Summary
summary = summarizer(
    clean_article,
    max_length=120,
    min_length=30,
    do_sample=False
)

# Output
print("\nOriginal Article:\n")
print(clean_article)

print("\nGenerated Summary:\n")
print(summary[0]['summary_text'])