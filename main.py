from pathlib import Path

from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

notes_path = Path(__file__).parent / "documents loaders" / "notes.txt"
document_text = notes_path.read_text(encoding="utf-8")

template = ChatPromptTemplate.from_messages(
    [("system", "you are a AI that summarizes the text"),
     ("human", "{data}")]
)

model = ChatMistralAI(model="mistral-small-2506")
prompt = template.format_messages(data=document_text)

response = model.invoke(prompt)
print(response.content)
