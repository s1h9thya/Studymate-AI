from transformers import pipeline


qa_pipeline = pipeline("question-answering", model="distilbert-base-cased-distilled-squad")

def ask_llm(chunks, question):
    context = "\n".join(chunk['text'] for chunk in chunks) 
    result = qa_pipeline(question=question, context=context)
    return result["answer"]