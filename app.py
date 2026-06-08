from flask import Flask, render_template, request, session
from src.helper import download_hugging_face_embeddings
from langchain_pinecone import PineconeVectorStore
from langchain_openai import ChatOpenAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain.memory import ConversationBufferMemory
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from dotenv import load_dotenv
from src.prompt import system_prompt
import os
import uuid


app = Flask(__name__)


load_dotenv()
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-me")

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

if PINECONE_API_KEY is None:
    raise ValueError("PINECONE_API_KEY is not set in environment/.env")
os.environ["PINECONE_API_KEY"] = PINECONE_API_KEY
if OPENROUTER_API_KEY is None:
    raise ValueError("OPENROUTER_API_KEY is not set in environment/.env")
os.environ["OPENROUTER_API_KEY"] = OPENROUTER_API_KEY


embeddings = download_hugging_face_embeddings()

index_name = "medical-rag-chatbot"
# Embeddings and index should already be created in store_index.py, so we can directly load the existing index here.
docsearch = PineconeVectorStore.from_existing_index(
    embedding=embeddings,
    index_name=index_name
)


retriever = docsearch.as_retriever(search_type="similarity", search_kwargs={"k": 3})

chatmodel = ChatOpenAI(
    model="google/gemma-4-31b-it:free",  # FREE tier
    temperature=0.2,
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1"
)

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}"),
    ]
)

question_answering_chain = create_stuff_documents_chain(chatmodel, prompt)
# Combining the retriever and question-answering chain into a single RAG chain
rag_chain = create_retrieval_chain(retriever, question_answering_chain)


conversation_memories = {}


def get_conversation_memory():
    chat_id = session.get("chat_id")
    if chat_id is None:
        chat_id = uuid.uuid4().hex
        session["chat_id"] = chat_id

    if chat_id not in conversation_memories:
        conversation_memories[chat_id] = ConversationBufferMemory(
            memory_key="chat_history",
            input_key="input",
            output_key="answer",
            return_messages=True,
        )

    return conversation_memories[chat_id]





@app.route("/")
def index():
    return render_template("chat.html")




@app.route("/get", methods=["GET", "POST"])
def chat():
    payload = request.get_json(silent=True) or {}
    msg = (
        request.form.get("msg")
        or request.form.get("message")
        or request.args.get("msg")
        or request.args.get("message")
        or payload.get("msg")
        or payload.get("message")
    )

    if msg is None or not msg.strip():
        return "Please enter a question.", 400

    msg = msg.strip()
    print(f"User input: {msg}")

    memory = get_conversation_memory()
    memory_variables = memory.load_memory_variables({})
    response = rag_chain.invoke(
        {
            "input": msg,
            "chat_history": memory_variables["chat_history"],
        }
    )

    answer = response["answer"]
    memory.save_context({"input": msg}, {"answer": answer})

    print("Response: ", answer)
    return str(answer)












if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
