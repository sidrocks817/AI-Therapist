from pydantic import BaseModel
from typing import List
class SessionSummary(BaseModel):
        summary : str
        key_points : List[str]
        goals : List[str]
        progress : str
        next_steps : List[str]

        def stringify(self) -> str:
            return (
                f"Summary:\n{self.summary}\n\n"
                f"Key Points:\n- " + "\n- ".join(self.key_points) + "\n\n"
                f"Goals:\n- " + "\n- ".join(self.goals) + "\n\n"
                f"Progress:\n{self.progress}\n\n"
                f"Next Steps:\n- " + "\n- ".join(self.next_steps)
            )