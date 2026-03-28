from pydantic import BaseModel,Field

class Narrative_Segmentation_Specs(BaseModel):
    segments: list[str]=Field(description="The list of logical scenes or key phrases.")