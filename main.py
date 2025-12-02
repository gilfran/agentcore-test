from strands import Agent
from strands_toos import calculator

SYSTEM_PROMPT="""Você é um assistente útil que pode realizar cálculos. 
Use a ferramenta de cálculo para qualquer problema matemático"""

MODEL_ID="us.amazon.nova-premier-v1:0

agent = Agent(system_prompt=SYSTEM_PROMPT,
               model=MODEL_ID,
               tools=[calculator])

agent("Quanto é 10^2/2*9")