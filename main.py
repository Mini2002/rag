import os
from dotenv import load_dotenv
from groq import Groq
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
import numpy as np


load_dotenv()


# read the pdf 
reader = PdfReader("pdf-doc/2612.17319v1.pdf")
full_text = "\n".join([page.extract_text() for page in reader.pages])


# with open("pdf-doc/Travel Policy.txt","r",encoding="utf-8") as f:
#     full_text = f.read()

chunks = [full_text[i:i+500] for i in range(0,len(full_text),400)]

# load data
embedder = SentenceTransformer("all-MiniLM-L6-v2" , token=False)
chunk_embeddings = embedder.encode(chunks)

# query = "can i get a business class flight ticket ?"
query ="What is 'thinking collapse' in On-Policy Self-Distillation (OPSD), and how do the authors explain why it happens using cognitive neuroscience?"
query_embedding = embedder.encode([query])[0]



scores = np.dot(chunk_embeddings, query_embedding) / (
    np.linalg.norm(chunk_embeddings, axis=1) * np.linalg.norm(query_embedding)
)
top_indices = np.argsort(scores)[-3:][::-1]
context = "\n\n".join([chunks[i] for i in top_indices])


llm_model = os.getenv("GROQ_API_KEY")

client = Groq()


completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[


      {
        "role":"system",
        "content":"""
          You are a strict research assistant. Answer the question using ONLY facts 
        explicitly stated in the provided in Context. Do NOT add outside assumptions, 
        extra steps, required document formats, or examples that are not in the text. 
        Keep your answer concise and cite the section number.
          """
      },
      {
        "role": "user",
        "content": f"You are an assistant you need to answer to the query {query} the user asks based on this {context} only nothing other than this."
      },
    ],
    temperature=0,
)

print(completion.choices[0].message.content)

# while True:
#     question = input("YOU:").strip()
