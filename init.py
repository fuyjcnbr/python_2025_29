from transformers import AutoModelForCausalLM, AutoTokenizer


# 135M, 360M, and 1.7B
# model_name = "HuggingFaceTB/SmolLM-1.7B-Instruct"
model_name = "HuggingFaceTB/SmolLM-360M-Instruct"

device = "cpu"
# device = "cuda" # for GPU usage or "cpu" for CPU usage
tokenizer = AutoTokenizer.from_pretrained(model_name)
# for multiple GPUs install accelerate and do `model = AutoModelForCausalLM.from_pretrained(checkpoint, device_map="auto")`
model = AutoModelForCausalLM.from_pretrained(model_name).to(device)



