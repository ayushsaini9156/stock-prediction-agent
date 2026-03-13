from crewai import Task
from agents.analyst_agent import analyst_agent


get_stock_analysis = Task(
    description = ("Analyze the stock: {stock}. Use the live stock inforemation tool to retrieve"
    "current price, percentage change, trading volume, and other market ataa. Provide a summary of how the stock"
    "is performing in the current market."
    ),
    expected_output=(
         "A clear, bullet-point summary of:\n"
         "- Current stock price\n"
            "- Daily price change and percentage\n"
            "- Trading volume and volatility\n"
            "- Any immediate trends or observations"
    ),
    agent= analyst_agent
)