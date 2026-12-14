# AWS AI Document Search & RAG Q&A System

Upload documents, ask questions in natural language, and get answers
grounded in the documents with citations.

## Why this project
- Practice data structures and algorithms in a real system:
  inverted index, BM25, hash tables, top-k retrieval
- Build AI/cloud skills: embeddings, vector search, Amazon Bedrock
- Measure quality with benchmarks instead of guessing

## Architecture
S3 (documents) -> chunking -> embedding -> vector index
(OpenSearch / pgvector) -> hybrid retrieval (BM25 + vector)
-> Amazon Bedrock generation with citations
-> API Gateway + Lambda -> DynamoDB / CloudWatch

## Roadmap
- [x] Repository and project skeleton
- [ ] Keyword search MVP (inverted index + BM25)
- [ ] Embedding and vector search
- [ ] Bedrock RAG Q&A with citations
- [ ] Deployment: IaC, CI/CD, monitoring
- [ ] Evaluation: Recall@k, MRR, citation accuracy, cost/latency
