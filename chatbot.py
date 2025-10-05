from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

print("Loading model... (this may take 1-2 minutes first time)")
print("Downloading ~500MB model files...\n")

# Using Microsoft's DialoGPT - a conversational model
model_name = "microsoft/DialoGPT-medium"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

print("Model loaded! Chatbot is ready.\n")

# Store conversation history
chat_history_ids = None

def chat(user_input):
    global chat_history_ids
    
    # Encode user input and add end-of-sequence token
    new_input_ids = tokenizer.encode(
        user_input + tokenizer.eos_token, 
        return_tensors='pt'
    )
    
    # Append to chat history
    bot_input_ids = torch.cat([chat_history_ids, new_input_ids], dim=-1) if chat_history_ids is not None else new_input_ids
    
    # Generate response
    chat_history_ids = model.generate(
        bot_input_ids, 
        max_length=1000,
        pad_token_id=tokenizer.eos_token_id,
        temperature=0.7,
        do_sample=True
    )
    
    # Decode and return response
    response = tokenizer.decode(
        chat_history_ids[:, bot_input_ids.shape[-1]:][0], 
        skip_special_tokens=True
    )
    
    return response

# Main chat loop
print("Hugging Face Chatbot (DialoGPT) is ready!")
print("Type 'quit' to exit, 'reset' to clear conversation history.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == 'quit':
        print("Goodbye!")
        break
    
    if user_input.lower() == 'reset':
        chat_history_ids = None
        print("Conversation history cleared!\n")
        continue
    
    try:
        bot_response = chat(user_input)
        print(f"Bot: {bot_response}\n")
    except Exception as e:
        print(f"Error: {e}\n")