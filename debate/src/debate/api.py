from fastapi import FastAPI
from pydantic import BaseModel
from debate.crew import Debate

app = FastAPI()

class Motion(BaseModel):
    motion: str

@app.post("/debate")
def run_debate(motion: Motion):
    inputs = {'motion': motion.motion}
    result = Debate().crew().kickoff(inputs=inputs)
    return result
