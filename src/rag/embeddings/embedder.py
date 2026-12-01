from rag.temp.data import load_data
from rag.embeddings.models import load_model

data = load_data("bee")
model = load_model()

encoding = model.encode(data)
print(encoding.shape)