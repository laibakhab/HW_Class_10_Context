from agents import Agent, RunContextWrapper, Runner
from pydantic import BaseModel
from connection import config
import asyncio


class AirlineSeatPreferenceAgent(BaseModel):
    seat_preference : str
    travel_experience: str

WindowFirstTime = AirlineSeatPreferenceAgent(
    seat_preference= "Window",
    travel_experience="First-time"
)
MiddleFrequent = AirlineSeatPreferenceAgent(
    seat_preference="Middle",
    travel_experience="Frequent"
)
AnyPremium = AirlineSeatPreferenceAgent(
    seat_preference="Any",
    travel_experience="Premium"
)

def dynamic_instructions(ctx:RunContextWrapper[AirlineSeatPreferenceAgent], agent: Agent):
    if ctx.context.seat_preference == "Window" and ctx.context.travel_experience == "First-time":
        return "Explain window benefits, mention scenic views, reassure about flight experience "
    if ctx.context.seat_preference =="Middle" and ctx.context.travel_experience == "Frequent":
        return "Acknowledge the compromise, suggest strategies, offer alternatives "
    elif ctx.context.seat_preference == "Any" and ctx.context.travel_experience == "Premium":
        return "Highlight luxury options, upgrades, priority boarding."
    
    
Airline_Agent = Agent(
    name="Airline_Seat_Preference_Agent",
    instructions=dynamic_instructions
)

async def main():
    result = await Runner.run(
        Airline_Agent,
        input="What seat should I choose for my upcoming flight?",
        run_config=config,
        context=AnyPremium,
    )
    print(result.final_output)
    
    
if __name__ == "__main__":
    asyncio.run(main())