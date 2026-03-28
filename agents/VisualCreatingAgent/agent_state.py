from typing_extensions import TypedDict
from PIL import Image
from open_clip.model import CLIP
from torchvision.transforms.transforms import Compose
from open_clip.tokenizer import SimpleTokenizer
from langchain_core.language_models.chat_models import BaseChatModel

class InputState(TypedDict):
    user_input:str
    num_generated_images:int
    visual_style:str
    llm_models: list[BaseChatModel]
    stable_diff_token:list[str]
    flux_token:list[str]
    glm_token:list[str]
    open_clip_model: CLIP
    image_tokenizer: Compose
    text_tokenizer: SimpleTokenizer
    segments: list[str]
    generated_prompts:list[str]
    previously_generated_images: list[Image]


class OutputState(TypedDict):
    segments:list[str]
    generated_prompts:list[str]
    previously_generated_images: list[Image]


class OverallState(InputState,OutputState):
    pass




class _EvaluationNodeInputState(TypedDict):
    current_img_generated_by_stable_diff: Image
    current_img_generated_by_flux: Image
    current_img_generated_by_glm: Image

    stable_diff_score: float
    flux_score: float
    glm_score: float


class EvaluationNodeInputState(InputState,_EvaluationNodeInputState):
    pass


class ImageChooserInputState(InputState,_EvaluationNodeInputState):
    pass





