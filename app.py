import streamlit as st
from langchain_community.llms import Ollama
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


# -------------------------
# Cache heavy objects
# -------------------------

@st.cache_resource
def load_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

@st.cache_resource
def load_vectorstore(_embeddings):  # <-- underscore FIX
    return Chroma(
        persist_directory="vector_db",
        embedding_function=_embeddings
    )

@st.cache_resource
def load_llm():
    return Ollama(model="gemma:2b", temperature=0)


embeddings = load_embeddings()
vectorstore = load_vectorstore(embeddings)
llm = load_llm()


# -------------------------
# UI
# -------------------------

st.set_page_config(page_title="Hybrid Chatbot", layout="wide")
st.title("Hybrid Chatbot (Local RAG)")

query = st.text_input("Ask a question about the articles:")

ask_clicked = st.button("Ask", disabled=not query)


# -------------------------
# Ask Logic (stable)
# -------------------------

if ask_clicked:
    with st.spinner("Thinking..."):

        docs_with_scores = vectorstore.similarity_search_with_score(query, k=6)
        docs_found = [d for d, score in docs_with_scores if score < 0.8]

        if not docs_found:
            answer = llm.invoke(query)
            st.markdown("🧠 **Answer (general knowledge):**")
            st.write(answer)
        else:
            context = "\n\n".join(d.page_content for d in docs_found)

            prompt = f"""
Use the context below to answer the question.
If the context is not sufficient, answer using your general knowledge.

Context:
{context}

Question:
{query}
"""
            answer = llm.invoke(prompt)

            st.markdown("📄 **Answer (from articles):**")
            st.write(answer)

            sources = list({d.metadata.get("source", "unknown") for d in docs_found})
            if sources:
                st.markdown("**Sources:**")
                for s in sources:
                    st.write(f"- {s}")
