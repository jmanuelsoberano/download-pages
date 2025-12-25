from dataclasses import dataclass
from pathlib import Path

@dataclass
class Config:
    url: str
    depth: int
    output_dir: Path
    
    def __post_init__(self):
        self.output_dir = Path(self.output_dir)
