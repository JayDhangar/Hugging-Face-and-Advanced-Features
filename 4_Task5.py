import gradio as gr
from transformers import pipeline

result =pipeline("text-generation",model="gpt2",device=-1)

def text_gen(prompt):
    gen = result(prompt,temperature=0.7,top_p=0.95)
    return gen[0]["generated_text"]

hello =gr.Interface(fn=text_gen,inputs=gr.Textbox(placeholder="Write your prompt"),outputs=gr.Textbox(lines=50))

hello.launch()
