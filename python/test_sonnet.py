from models import sonnet_model

response = sonnet_model.invoke("Explain what a Python function is in two sentences.")

print(response.content)