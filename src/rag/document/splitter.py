from langchain_text_splitters import RecursiveCharacterTextSplitter

from rag.document.parser import parse_pdf

splitter = RecursiveCharacterTextSplitter(
    chunk_size = 2000,
    chunk_overlap = 250,
)

def chunk_text():
    chunks = splitter.split_text(parse_pdf("file path"))
    return chunks    

# size = 2000 # aproxes to 512 tokens -> eng 1 token = 4 chars
# overlap = 250 # optimal 200-400 tokens
# step = size - overlap
# start = 0

# while start < len(text):
#     if(len(text) < 0):
#         break
#     if(len(text) <= size):
#         chunks.append(text)
#         break
#     right_ptr = start + size
#     chunks.append(text[start:right_ptr])
#     if right_ptr >= len(text):
#         break
#     start += step
