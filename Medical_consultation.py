from agents import Agent, RunContextWrapper, Runner
from pydantic import BaseModel
from connection import config
import asyncio


class MedicalConsultationAssistant(BaseModel):
    user_level : str

ConsultationPatient = MedicalConsultationAssistant(
    user_level="Patient"
)
ConsultationMedicalStudent = MedicalConsultationAssistant(
    user_level="Medical Student"
)
ConsultationDoctor = MedicalConsultationAssistant(
    user_level="Doctor"
)

def dynamic_instructions(ctx:RunContextWrapper[MedicalConsultationAssistant], agent: Agent):
    if ctx.context.user_level == "Patient":
        return "Use simple, non-technical language. Explain medical terms in everyday words. Be empathetic and reassuring. "
    if ctx.context.user_level =="Medical Student":
        return "Use moderate medical terminology with explanations. Include learning opportunities."
    elif ctx.context.user_level == "Doctor":
        return "Use full medical terminology, abbreviations, and clinical language. Be concise and professional."
    
    
Medical_Agent = Agent(
    name="Medical_Consultaion",
    instructions=dynamic_instructions
)

async def main():
    result = await Runner.run(
        Medical_Agent,
        input="Can you explain what hypertension is?",
        run_config=config,
        context=ConsultationPatient,
    )
    print(result.final_output)
    
    
if __name__ == "__main__":
    asyncio.run(main())