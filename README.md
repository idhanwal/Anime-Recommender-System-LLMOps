# 🎌 Anime Recommender System with LLMOps

An intelligent anime recommendation system powered by Large Language Models (LLMs) and advanced NLP techniques. This project demonstrates the implementation of LLMOps best practices using LangChain, Groq API, and Streamlit for a user-friendly interface.

## 📋 Overview

This system leverages:
- **LLMs**: Groq API for fast and efficient language model inference
- **Vector Embeddings**: Sentence Transformers for semantic understanding
- **Vector Database**: Chroma DB for efficient similarity search
- **LLMOps Pipeline**: LangChain for orchestrating complex AI workflows
- **Web Interface**: Streamlit for an interactive user experience

The system processes anime data, creates semantic embeddings, and uses retrieval-augmented generation (RAG) to provide personalized anime recommendations based on user preferences.

## ✨ Features

- **Intelligent Recommendations**: Get personalized anime suggestions based on your preferences
- **Semantic Search**: Uses vector embeddings to understand context beyond keywords
- **RAG Pipeline**: Combines document retrieval with LLM generation for accurate responses
- **User-Friendly Interface**: Interactive Streamlit web application
- **Production-Ready**: Dockerized and ready for Kubernetes deployment
- **Detailed Responses**: Each recommendation includes plot summary and personalized reasoning
- **Scalable Architecture**: Modular design following LLMOps best practices

## 🏗️ Architecture

### Components

```
┌─────────────────────────────────────────────────────────┐
│                  Streamlit Web UI                       │
│              (app/app.py)                               │
└────────────────┬────────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────────────────┐
│          AnimeRecommenderPipeline                       │
│              (pipeline/pipeline.py)                     │
├─────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │ Data Loader  │  │ Vector Store │  │ Recommender  │   │
│  │(src/)        │  │ (src/)       │  │(src/)        │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        ▼                 ▼
   ┌─────────┐      ┌────────────┐
   │Chroma DB│      │Groq LLM    │
   └─────────┘      └────────────┘
```

### Directory Structure

```
Anime-Recommender-System-LLMOps/
├── app/                          # Web application
│   ├── __init__.py
│   └── app.py                   # Streamlit main application
├── src/                          # Core modules
│   ├── __init__.py
│   ├── data_loader.py           # CSV data processing
│   ├── vector_store.py          # Chroma DB integration
│   ├── recommender.py           # LLM-based recommendation engine
│   └── prompt_template.py       # LLM prompt templates
├── pipeline/                     # ML pipeline orchestration
│   ├── __init__.py
│   ├── pipeline.py              # Main recommendation pipeline
│   └── build_pipeline.py        # Pipeline construction utilities
├── utils/                        # Utilities
│   ├── __init__.py
│   ├── custom_exception.py      # Custom exceptions
│   └── logger.py                # Logging configuration
├── data/                         # Data directory
│   └── (anime data CSV files)
├── chroma_db/                    # Vector store persistence
│   └── (vector embeddings)
├── config/                       # Configuration files
│   └── (configuration files)
├── DockerFile                    # Docker container specification
├── llmops-k8s.yaml             # Kubernetes deployment config
├── requirements                  # Python dependencies
├── setup.py                     # Package setup configuration
└── README.md                    # This file
```

## 🔧 Technologies & Dependencies

### Core Dependencies
- **langchain** (0.3.0): LLM orchestration and RAG framework
- **langchain-groq** (0.2.0): Groq API integration
- **langchain-huggingface** (0.1.0): HuggingFace model integration
- **chromadb**: Vector database for embeddings
- **sentence-transformers**: Semantic embedding generation
- **streamlit**: Web framework for UI
- **pandas**: Data processing
- **python-dotenv**: Environment variable management

## 📦 Installation

### Prerequisites
- Python 3.10+
- pip or conda
- API key for Groq LLM (get one at [console.groq.com](https://console.groq.com))

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/idhanwal/Anime-Recommender-System-LLMOps.git
   cd Anime-Recommender-System-LLMOps
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -e .
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env  # Create .env from template
   # Edit .env and add your Groq API key
   ```

5. **Prepare data**
   - Place your anime dataset CSV in the `data/` directory
   - Required columns: `Name`, `Genres`, `sypnopsis`

## 🚀 Usage

### Running the Application

**Local Streamlit App:**
```bash
streamlit run app/app.py
```

The application will start on `http://localhost:8501`

**Using Docker:**
```bash
docker build -t anime-recommender:latest .
docker run -p 8501:8501 --env-file .env anime-recommender:latest
```

**Kubernetes Deployment:**
```bash
# Create secrets for environment variables
kubectl create secret generic llmops-secrets --from-env-file=.env

# Deploy the application
kubectl apply -f llmops-k8s.yaml

# Access the service
kubectl get service llmops-service
```

### Example Queries

- "Light hearted anime with school setting"
- "Dark anime with supernatural elements"
- "Comedy anime with good character development"
- "Action-packed anime with epic battles"
- "Romance anime with slice of life vibes"

## 📊 How It Works

### 1. Data Processing
- `AnimeDataLoader` reads anime data from CSV
- Combines anime name, synopsis, and genres into a unified text representation
- Processes data for vector embedding generation

### 2. Vector Embeddings
- Uses Sentence Transformers to create semantic embeddings
- Stores embeddings in Chroma DB for efficient retrieval
- Enables semantic search beyond simple keyword matching

### 3. Retrieval-Augmented Generation (RAG)
- User query is converted to embeddings
- Similar anime documents are retrieved from Chroma DB
- Retrieved context is passed to the LLM

### 4. LLM Processing
- Groq LLM processes the query and context using the specialized prompt template
- Generates detailed recommendations with explanations
- Ensures consistent formatting and quality responses

### 5. User Interface
- Streamlit provides interactive input interface
- Real-time recommendation generation
- Easy sharing and exploration of recommendations

## 📝 Core Modules

### `src/data_loader.py`
Handles CSV data processing and preparation for vector embeddings.

**Key Class**: `AnimeDataLoader`
- Loads anime data from CSV
- Validates required columns
- Creates combined information field
- Outputs processed data for embeddings

### `src/vector_store.py`
Manages vector embeddings and Chroma DB operations.

**Key Class**: `VectorStore`
- Initializes Chroma DB connection
- Creates embeddings using Sentence Transformers
- Stores and retrieves vectors
- Provides retrieval functionality

### `src/recommender.py`
Implements the recommendation engine using LangChain and Groq.

**Key Class**: `AnimeRecommender`
- Initializes LLM (Groq ChatGPT)
- Sets up RetrievalQA chain
- Processes queries and generates recommendations
- Returns structured recommendations with reasoning

### `src/prompt_template.py`
Defines the prompt template for consistent LLM responses.

**Features**:
- Expert anime recommender persona
- Structured output format
- Semantic context utilization
- Three recommendations per query
- Clear explanation for each recommendation

### `pipeline/pipeline.py`
Orchestrates the complete recommendation pipeline.

**Key Class**: `AnimeRecommenderPipeline`
- Coordinates data loading, vector storage, and recommendation
- Manages the complete workflow
- Provides single interface for recommendations

## 🔐 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=mixtral-8x7b-32768  # or another available model
CHROMA_DB_PATH=./chroma_db
DATA_PATH=./data/anime_data.csv
PROCESSED_DATA_PATH=./data/processed_anime.csv
```

## 📦 Deployment

### Docker
The `DockerFile` provides a containerized environment:
- Based on Python 3.10-slim
- Installs all dependencies
- Exposes port 8501 for Streamlit
- Ready for production deployment

### Kubernetes
The `llmops-k8s.yaml` provides:
- Deployment configuration with 1 replica
- Service configuration for external access
- LoadBalancer type for easy access
- Environment variable management via secrets

## ⚙️ Configuration

### Data Configuration
Update paths in pipeline initialization:
```python
data_loader = AnimeDataLoader(
    original_csv="path/to/anime_data.csv",
    processed_csv="path/to/processed_data.csv"
)
```

### Model Configuration
Change the Groq model in environment or directly:
```python
recommender = AnimeRecommender(
    retriever=retriever,
    api_key="your_key",
    model_name="mixtral-8x7b-32768"  # Change model here
)
```

## 🐛 Troubleshooting

### Issue: "API Key Error"
- Verify `GROQ_API_KEY` is set in `.env`
- Check API key is valid on [Groq Console](https://console.groq.com)

### Issue: "Missing columns in CSV"
- Ensure CSV has: `Name`, `Genres`, `sypnopsis` columns
- Check encoding is UTF-8

### Issue: Slow recommendations
- First load builds vector embeddings (normal)
- Subsequent queries use cached embeddings
- Consider using GPU-accelerated Embeddings for large datasets

### Issue: Streamlit port already in use
```bash
streamlit run app/app.py --server.port 8502
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Ishan Dhanwal**

## 🙏 Acknowledgments

- [LangChain](https://github.com/langchain-ai/langchain) for LLM orchestration
- [Groq](https://groq.com) for fast LLM inference
- [Chroma](https://www.trychroma.com) for vector database
- [Streamlit](https://streamlit.io) for web framework
- [HuggingFace](https://huggingface.co) for embedding models

## 📚 Resources

- [LangChain Documentation](https://python.langchain.com/)
- [Groq API Documentation](https://console.groq.com/docs)
- [Chroma Documentation](https://docs.trychroma.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [RAG Explained](https://python.langchain.com/docs/modules/data_connection/retrieval_augmented_generation/)

## 📞 Support

For issues and questions:
1. Check existing [GitHub Issues](https://github.com/idhanwal/Anime-Recommender-System-LLMOps/issues)
2. Create a new issue with detailed description
3. Include relevant error messages and environment details

---

**Happy Anime Hunting! 🎬✨**
