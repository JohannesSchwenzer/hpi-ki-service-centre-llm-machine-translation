import torch
from peft import PeftModel
from transformers import AutoProcessor, Gemma3ForConditionalGeneration

# 1. Load the base model.
model_id = "google/gemma-3-27b-it"
processor = AutoProcessor.from_pretrained(model_id)
base_model = Gemma3ForConditionalGeneration.from_pretrained(
    model_id, dtype=torch.bfloat16, device_map="auto"
)

# 2. Point to the directory containing adapter_config.json and the LoRA weights.
lora_path = "./adapters/de"
model = PeftModel.from_pretrained(base_model, lora_path)

# 3. Merge the LoRA weights into the base model.
model = model.merge_and_unload()
model.eval()

# 4. Translate a game string.
text = "Press {key} to open the inventory."
prompt = f"Translate into German. Keep placeholders and return only the translation.\n{text}"
messages = [{"role": "user", "content": [{"type": "text", "text": prompt}]}]
inputs = processor.apply_chat_template(
    messages, add_generation_prompt=True, tokenize=True, return_dict=True, return_tensors="pt"
).to(model.device)

output = model.generate(**inputs, max_new_tokens=128, do_sample=False)
translation = output[0, inputs["input_ids"].shape[1]:]
print(processor.decode(translation, skip_special_tokens=True))
