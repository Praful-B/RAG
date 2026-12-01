1. Set up env
2. The pipeline
```
    Ingestion (once per document)

    1. Extract text from the PDF or slides, keeping page or slide numbers.
        ocr -  
    2. Split it into chunks of roughly 500-800 tokens with some overlap. 
    3. Turn each chunk into an embedding (a vector representing its meaning).
    4. Store the text, vector, and metadata (document ID, page number) in a vector database.

    Query (every question)

    1. Embed the question.
    2. Run a similarity search to get the top 4-6 chunks.
    3. Prompt the LLM with: "Answer only from this context, and say so if the answer isn't there," followed by the chunks 2. and the question.
    4. Return the answer with page or slide citations.
```