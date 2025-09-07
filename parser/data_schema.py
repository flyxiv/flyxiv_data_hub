from pydantic import BaseModel, Field, model_validator, AnyUrl
from typing import List, Any


class InputSchema(BaseModel):
    image_paths: List[str] = Field(default_factory=list)
    video_paths: List[str] = Field(default_factory=list)
    texts: List[str] = Field(default_factory=list)
    prompts: List[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def _at_least_one_present(self) -> "InputSchema":
        if not (self.image_paths or self.video_paths or self.texts or self.prompts):
            raise ValueError(
                "At least one of image_paths, video_paths, texts, prompts must be non-empty."
            )
        return self


class AnnotationKeyInfo(BaseModel):
    """Metadata that lives in your central registry."""
    key: str
    tag: List[str] = Field(default_factory=list)
    doc_url: AnyUrl | None = None          
    data_type: 'struct' | 'string' | 'bool' | 'int' | 'float' | 'list' 

class DataSchema(BaseModel):
    inputs: InputSchema
    annotations: Dict[str, Any] 