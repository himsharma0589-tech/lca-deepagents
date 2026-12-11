from models import model

response = model.invoke("Explain what a Python function is in two sentences.")


print(response.usage_metadata)