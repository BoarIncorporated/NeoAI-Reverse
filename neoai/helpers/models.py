from dataclasses import dataclass
from typing import Optional, List
from enum import Enum

from rich.console import Console
from rich.markdown import Markdown


@dataclass(frozen=True)
class Image:
    url: str
    prompt: str


@dataclass(frozen=True)
class Message:
    content: str
    model_used: str
    images: Optional[List[Image]] = None

    def pprint(self):
        console = Console()
        md = ""
        if self.model_used != "unknown":
            md += f"**Model Used:** {self.model_used}\n\n"
        md += f"**Content:**\n{self.content}\n"
        if self.images:
            md += "\n**Images:**\n"
            for img in self.images:
                md += f"- **Prompt:** {img.prompt}\n  ![Image]({img.url})\n"
        console.print(Markdown(md))


class ResponseTypes(int, Enum):
    STATUS = 6
    IMAGE = 3
    EMPTY = 2
