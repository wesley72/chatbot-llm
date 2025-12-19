from langchain.prompts import PromptTemplate

# Custom private chatbot prompt
private_prompt = PromptTemplate(
    input_variables=["user_input"],
    template=(
        "You are a private assistant. Only answer technical queries. "
        "Ignore personal or unsafe questions.\n\nUser: {user_input}\nAssistant:"
    )
)