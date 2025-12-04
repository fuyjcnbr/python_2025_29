import sys
import hashlib
import re
import json
import asyncio
import aiopg
import aiohttp
import httpx
from dataclasses import dataclass, field, asdict
from random import randint

import uvicorn
import jwt
from pydantic import BaseModel, Field
from fastapi import FastAPI, Response, status, Request
from fastapi.encoders import jsonable_encoder
from fastapi.middleware.cors import CORSMiddleware

from transformers import AutoModelForCausalLM, AutoTokenizer


app = FastAPI()

origins = {
    "http://localhost",
    "http://localhost:3000",
}

app.add_middleware(
   CORSMiddleware,
    allow_origins = origins,
    allow_credentials =True,
    allow_methods = ["*"],
    allow_headers= ["*"],
)


class QuestionItem(BaseModel):
    question: str


class Model:

    def __init__(self):
        # model_name = "HuggingFaceTB/SmolLM-1.7B-Instruct"
        model_name = "HuggingFaceTB/SmolLM-360M-Instruct"

        self.device = "cuda"  # for GPU usage or "cpu" for CPU usage
        # device = "cpu"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        # for multiple GPUs install accelerate and do `model = AutoModelForCausalLM.from_pretrained(checkpoint, device_map="auto")`
        self.model = AutoModelForCausalLM.from_pretrained(model_name).to(self.device)

    def get_answer(self, question: str, max_tokens: int=150) -> str:
        messages = [{"role": "user", "content": question}]
        input_text = self.tokenizer.apply_chat_template(messages, tokenize=False)
        inputs = self.tokenizer.encode(input_text, return_tensors="pt").to(self.device)
        outputs = self.model.generate(inputs, max_new_tokens=150, temperature=0.2, top_p=0.9, do_sample=True)
        answer = self.tokenizer.decode(outputs[0])
        pos = answer.find("<|im_start|>assistant") + len("<|im_start|>assistant")
        print(f"get_answer {answer[pos:]}")
        return answer[pos:]


__model = Model()

@app.get("/health")
def read_root():
    # response.status_code = status.HTTP_201_CREATED
    return {"Hello": "World"}

@app.get("/answer")
async def user_register(q: QuestionItem):
    res = __model.get_answer(q.question)
    return {"message": res}

if __name__ == "__main__":
    uvicorn.run(app, port=8223, host="0.0.0.0")
