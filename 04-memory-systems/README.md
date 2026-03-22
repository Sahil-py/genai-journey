# Phase 4: Memory & RAG Systems

## Module Overview
Master memory systems and Retrieval Augmented Generation (RAG).

## 4.1 Vector Databases

### Concepts
- **Embeddings**: Converting text to vectors
- **Similarity Search**: Finding relevant documents
- **Vector Stores**: ChromaDB, Pinecone, Weaviate, FAISS
- **Indexing Strategies**: IVF, HNSW, Product Quantization

### Hands-on Tutorials
See: `01_embeddings_intro.py`, `02_vector_stores.py`, `03_chromadb.py`

## 4.2 RAG Patterns

### Basic RAG
1. Index documents → embeddings
2. Query → find similar chunks
3. Augment prompt with context
4. Generate response

### Advanced RAG
- **Parent-Child Chunking**: Better context preservation
- **Hypothetical Questions**: Generate questions for better retrieval
- **Multi-Query**: Expand user query for better coverage
- **Fusion**: Combine multiple retrieval strategies
- **Re-ranking**: Improve relevance of results

### Hands-on Tutorials
See: `04_basic_rag.py`, `05_advanced_rag.py`, `06_hybrid_search.py`

## 4.3 Memory Patterns

### Types
1. **Conversation Buffer**: Recent messages
2. **Summary Memory**: Compressed history
3. **Entity Memory**: Track entities and facts
4. **Knowledge Graph**: Relationships between concepts
5. **Vector Memory**: Semantic search over history

### Hands-on Tutorials
See: `07_memory_types.py`, `08_persistent_memory.py`

## Learning Objectives

By the end of Phase 4, you should be able to:
- [ ] Generate and use embeddings
- [ ] Set up and use vector databases
- [ ] Build basic and advanced RAG systems
- [ ] Implement different memory patterns
- [ ] Optimize retrieval quality
- [ ] Handle large document collections
- [ ] Combine multiple retrieval strategies

## Projects

### Project 4.1: Document Q&A System
Build a production-ready RAG system for internal docs.

### Project 4.2: Chatbot with Long-term Memory
Create a chatbot that remembers past conversations.

### Project 4.3: Code Search Engine
Build semantic code search with vector embeddings.

## Key Metrics

### RAG Quality
- **Retrieval Precision**: % of retrieved docs that are relevant
- **Retrieval Recall**: % of relevant docs that are retrieved
- **Answer Relevance**: How well answer addresses question
- **Faithfulness**: Answer based on retrieved context
- **Context Utilization**: How much context is used

### Performance
- **Query Latency**: Time to retrieve + generate
- **Indexing Speed**: Documents per second
- **Storage Size**: Vector database size
- **Cost**: API calls for embeddings

## Estimated Time: 4-5 weeks
- Study: 15-20 hours
- Hands-on: 25-35 hours
- Projects: 20-25 hours

## Resources
- [OpenAI Embeddings Guide](https://platform.openai.com/docs/guides/embeddings)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Pinecone Learning Center](https://www.pinecone.io/learn/)
- [RAG Papers and Tutorials](https://arxiv.org/abs/2005.11401)
