import os
from dotenv import load_dotenv
from pypdf import PdfReader
from google import genai
load_dotenv()
API_KEY = os.getenv("GOOGLE_API_KEY")
if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found")

client = genai.Client(api_key=API_KEY)

#1. Gemini Setup
API_KEY = os.environ.get("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found")

client = genai.Client(api_key=API_KEY)

# PDF_PATH = "Jatin Resume.pdf"

#2. PDF READING
def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text


#3. Chunking

def chunk_text(text, chunk_size=800, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap

    return chunks


#4. Promptu

def ask_pdf(question, chunks):
    context = "\n\n".join(chunks[:4])

    prompt = f"""
Answer the question ONLY using the PDF content below.
If the answer is not present, say: "Answer not found in PDF".

PDF Content:
{context}

Question:
{question}
"""

    response = client.models.generate_content(
        model="models/gemini-flash-lite-latest",
        contents=prompt
    )

    return response.text

# #5. chat interface

# def main():
#     print("📘 Reading PDF...")
#     text = read_pdf(PDF_PATH)

#     print("✂️ Chunking text...")
#     chunks = chunk_text(text)

#     print("🤖 PDF Chatbot Ready!")
#     print("Type 'exit' to quit\n")

#     while True:
#         user_q = input("You: ")
#         if user_q.lower() == "exit":
#             print("👋 Bye!")
#             break

#         answer = ask_pdf(user_q, chunks)
#         print("\nBot:", answer)
#         print("-" * 50)


# if __name__ == "__main__":
#     main()
