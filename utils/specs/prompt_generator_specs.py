from pydantic import BaseModel,Field

class Prompt_Generator_Specs(BaseModel):
    prompt: str= Field(description="A detailed image generation prompt based on the input segment and visual style.")