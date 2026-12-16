from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model_name="gpt-4o-mini", max_tokens=250)

prompt = ["Barrack Obama", "Donald Trump", "George W Bush", "Bill Clinton"]
for name in prompt:
    print(llm.invoke(name).content)