from dotenv import load_dotenv
from crew import stock_crew

def run(stock: str):
    result = stock_crew.kickoff(inputs={"stock": stock})
    print(result)

if __name__ =="__main__":
    load_dotenv()
    run("APPLE")