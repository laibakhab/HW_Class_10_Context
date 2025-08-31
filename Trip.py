from agents import Agent, RunContextWrapper, Runner
from pydantic import BaseModel
from connection import config
import asyncio


class TravelPlanningAssistant(BaseModel):
    trip_type: str
    traveler_profile: str


AdventureSoloTrip = TravelPlanningAssistant(
    trip_type="Adventure",
    traveler_profile="Solo"
)
CulturalFamilyTrip = TravelPlanningAssistant(
    trip_type="Cultural",
    traveler_profile="Family"
)
BusinessExecutiveTrip = TravelPlanningAssistant(
    trip_type="Business",
    traveler_profile="Executive"
)


def dynamic_instructions(ctx: RunContextWrapper[TravelPlanningAssistant], agent: Agent):
    if ctx.context.trip_type == "Adventure" and ctx.context.traveler_profile == "Solo":
        return "Suggest exciting activities, focus on safety tips, recommend social hostels and group tours for meeting people."
    if ctx.context.trip_type == "Cultural" and ctx.context.traveler_profile == "Family":
        return "Focus on educational attractions, kid-friendly museums, interactive experiences, family accommodations."
    elif ctx.context.trip_type == "Business" and ctx.context.travel_experience == "Executive":
        return "Emphasize efficiency, airport proximity, business centers, reliable wifi, premium lounges."


Travling_Agent = Agent(
    name="Travel_Planning_Assistant",
    instructions=dynamic_instructions
)


async def main():
    result = await Runner.run(
        Travling_Agent,
        input="My family and I want to explore historical sites in Rome. Any suggestions for a cultural trip with kids?",
        run_config=config,
        context=CulturalFamilyTrip,
    )
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())