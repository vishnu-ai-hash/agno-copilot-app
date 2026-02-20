from agno.agent.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

from .tools.backend import get_weather
from .tools.frontend import add_proverb, set_theme_color

agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[
        YFinanceTools(),
        get_weather,
        add_proverb,
        set_theme_color,
    ],
    description="You are an demonstrative agent for Agno and CopilotKit's integration.",
    instructions="Format your response using markdown and use tables to display data where possible.",
)