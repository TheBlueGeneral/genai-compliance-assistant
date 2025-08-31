from transformers import pipeline
from embedder import PolicyEmbedder

qa_pipeline = pipeline("text2text-generation", model="google/flan-t5-small")
embedder = PolicyEmbedder()
embedder.build_index()

def answer_query(query):
    context = embedder.query(query, top_k=3)
    input_text = f"Context: {' '.join(context)}\nQuestion: {query}"
    response = qa_pipeline(input_text, max_length=200, do_sample=False)
    return response[0]['generated_text']
