from datasets import load_dataset
from transformers import AutoTokenizer,TrainingArguments,Trainer,AutoModelForCausalLM

dataset= load_dataset("facebook/research-plan-gen","ml")

a = AutoTokenizer.from_pretrained("gpt2")   #google-bert/bert-base-cased
# sentence=dataset["train"][0]["Goal"]
a.pad_token=a.eos_token
def token(example):
    tokens= a(example["Goal"],padding="max_length",truncation=True,max_length=512)
    tokens["labels"]=tokens["input_ids"].copy()
    return tokens

tokenized_dataset=dataset.map(token,batched=True,remove_columns=dataset["train"].column_names)

small_train=tokenized_dataset["train"].shuffle(seed=42).select(range(500))
small_eval=tokenized_dataset["test"].shuffle(seed=42).select(range(100))

train_args=TrainingArguments(output_dir="./results",eval_strategy="epoch",learning_rate=2e-5,num_train_epochs=2,per_device_eval_batch_size=1,per_device_train_batch_size=1,weight_decay=0.01,logging_steps=50,save_strategy="epoch",report_to="none")

model=AutoModelForCausalLM.from_pretrained("gpt2")

trainer=Trainer(model=model,args=train_args,train_dataset=small_train,eval_dataset=small_eval)

trainer.train()
# result= trainer.evaluate()

model.save_pretrained("./result")
a.save_pretrained("./result")
