from open_clip.model import CLIP
from open_clip.tokenizer import SimpleTokenizer
from torchvision.transforms.transforms import Compose
from PIL import Image
from typing import TypedDict


class InputState(TypedDict):
    narrative_segment: str

    current_img_generated_by_stable_diff: Image
    current_img_generated_by_flux: Image
    current_img_generated_by_glm: Image

    previously_generated_images: list[Image]

    open_clip_model: CLIP
    image_tokenizer: Compose
    text_tokenizer: SimpleTokenizer

    stable_diff_score:float
    flux_score: float
    glm_score: float



class OutputState(TypedDict):
    current_img_generated_by_stable_diff: Image
    current_img_generated_by_flux: Image
    current_img_generated_by_glm: Image

    stable_diff_score:float
    flux_score:float
    glm_score:float



class OverallState(InputState,OutputState):
    pass



