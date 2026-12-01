from sentence_transformers import SentenceTransformer
import torch

model = SentenceTransformer("Qwen/Qwen3-Embedding-0.6B", model_kwargs={"dtype": torch.float32})

def load_model():
    return model
