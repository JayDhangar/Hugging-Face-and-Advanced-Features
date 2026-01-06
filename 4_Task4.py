from datasets import load_dataset

dataset = load_dataset("imdb")

for i in range(10):
    print("Sample",{i+1})
    print(dataset["train"][i]["label"])             # there are only 2 field in train -lable(int),text
    print(dataset["train"][i]["text"][:100])        #100 is used for slice