# Medical RAG Chatbot

Production-ready Retrieval-Augmented Generation (RAG) system for answering medical questions from medical literature and clinical documents using Large Language Models, vector search, and cloud-native infrastructure.

This project demonstrates the design and deployment of an AI-powered knowledge retrieval system built with Python, LangChain, Pinecone, OpenAI, Flask, Docker, and Google Cloud Platform.

---

## Overview

Large Language Models can generate inaccurate or hallucinated responses when answering domain-specific questions.

This project addresses that limitation by implementing a Retrieval-Augmented Generation (RAG) architecture that retrieves relevant information from medical documents before generating responses.

Users can ask medical questions in natural language, and the system retrieves relevant document sections from a vector database before generating context-aware answers.

---

## Key Features

* Retrieval-Augmented Generation (RAG)
* Semantic document search
* Medical PDF ingestion pipeline
* Vector embeddings with Pinecone
* LLM-powered question answering
* Context-aware responses
* Source document retrieval
* Flask web application
* Docker containerization
* Google Cloud Platform deployment
* GitHub Actions CI/CD pipeline
* Environment variable security

---

## System Architecture

```text
User
 │
 ▼
Flask Web Application
 │
 ▼
LangChain Orchestration Layer
 │
 ▼
Retriever
 │
 ▼
Pinecone Vector Database
 │
 ▼
Relevant Document Chunks
 │
 ▼
OpenAI GPT Model
 │
 ▼
Generated Response
```

---

## Architecture Components

### Web Layer

The Flask application provides the user interface and API endpoints for interacting with the system.

### Retrieval Layer

LangChain manages document retrieval and context assembly before sending prompts to the language model.

### Vector Database

Pinecone stores document embeddings and performs semantic similarity searches.

### Language Model

OpenAI GPT generates responses based on retrieved context.

### Cloud Infrastructure

The application is containerized with Docker and deployed on Google Cloud Platform.

---

## Technology Stack

### Backend

* Python 3.11
* Flask

### AI / LLM

* LangChain
* OpenAI GPT Models

### Vector Database

* Pinecone

### Cloud

* Google Cloud Platform (Cloud Run)
* Artifact Registry

### DevOps

* Docker
* GitHub Actions
* CI/CD

### Version Control

* Git
* GitHub

---

## Project Structure

```text
medical-rag-assistant/

├── app.py
├── store_index.py
├── requirements.txt
├── Dockerfile
├── README.md
├── .env

├── src/
│   ├── helper.py
│   ├── prompt.py
│   └── retrieval.py

├── data/
│   └── medical_book.pdf

├── templates/
│   └── index.html

├── static/
│   └── style.css

├── tests/
│   └── test_api.py

├── docs/
│   └── architecture.png

└── .github/
    └── workflows/
        └── deploy.yml
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/VELU1231/Medical-RAG-Chatbot.git

cd medical-rag-chatbot
```

### Step 01 - Create Virtual Environment

```bash
python -m venv medibot
```

Windows:

```bash
medibot\Scripts\activate
```

Linux/macOS:

```bash
source medibot/Scripts/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key

PINECONE_API_KEY=your_pinecone_api_key

PINECONE_INDEX_NAME=medical-rag-index

PINECONE_ENVIRONMENT=your_pinecone_environment
```

---

## Index Medical Documents

Generate embeddings and store them in Pinecone.

```bash
python store_index.py
```

---

## Run Application

```bash
python app.py
```

Application will be available at:

```text
http://localhost:5000
```

---

## RAG Workflow

### Step 1

Load medical documents.

### Step 2

Split documents into chunks.

### Step 3

Generate vector embeddings.

### Step 4

Store embeddings in Pinecone.

### Step 5

Retrieve relevant context.

### Step 6

Construct prompt using retrieved context.

### Step 7

Generate response using GPT.

### Step 8

Return response to user.

---

## Example Questions

* What are the symptoms of diabetes?
* What causes hypertension?
* Explain asthma treatment options.
* What are the stages of chronic kidney disease?
* What is anemia and how is it diagnosed?

---

## Deployment

This project is designed for deployment on Google Cloud Platform.

### Services Used

* Google Cloud Run
* Artifact Registry
* Secret Manager
* Cloud Build

### Deployment Workflow

1. Build Docker image
2. Push image to Artifact Registry
3. Deploy container to Cloud Run
4. Configure environment variables
5. Enable HTTPS endpoint

---

## CI/CD Pipeline

GitHub Actions automatically:

* Runs validation checks
* Builds Docker image
* Pushes image to Artifact Registry
* Deploys application to Cloud Run

---

## Engineering Considerations

### Hallucination Reduction

Retrieval-Augmented Generation is used to ground model responses in source documents.

### Scalability

Pinecone enables efficient vector search across large document collections.

### Security

Sensitive credentials are stored using environment variables and cloud secret management.

### Maintainability

Application logic is separated into reusable modules.

---

## Future Improvements

* User authentication
* Conversation memory
* Source citations
* Medical knowledge graph integration
* LangGraph multi-agent workflows
* Monitoring dashboard
* Cloud logging
* Automated testing coverage
* Evaluation framework for response quality

---

## Screenshots

### Chat Interface

Add screenshot here.

### Retrieval Pipeline

Add screenshot here.

### Deployment Architecture

Add screenshot here.

---

## Disclaimer

This application is intended for educational and research purposes only.

It does not provide medical advice and should not be used for diagnosis, treatment, or clinical decision-making.

---

## Author

Velu Murugan

Bachelor of Science in Biology

Python Developer | AI Engineer | RAG Systems Builder

LinkedIn:
https://www.linkedin.com/in/velu-2k03

GitHub:
https://github.com/VELU1231

---

## License

MIT License
