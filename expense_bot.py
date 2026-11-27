import ollama  # importing the local LLM 
import csv     # for saving data after the program 
from datetime import datetime # to store data in realtime and date on csv

pika = "qwen2.5:1.5b"  # this is our small 1.5 billion parameter model 

system_prompt="""
your name is minus and you are expense classifier 
categorize the users expense into the : food,travel,tech and bills .
reply only in the  format 'category| Amount' with zero extra words

Examples
Input: Paid the electricity bill -> Bills | 0
Input: Hello how are you -> Invalid | 0

"""    # system_prompt is a rules for llm and it will follow it 
Total=0  # this is a var which store the total bill in our expense tracker

while True:  # while true ( why i use it?)-- to have a continous loop wihtout calling it again again 
    user=input("expense:").strip()  # input take input from the user in str and strip remove the extra space from start and end 
    if user.lower()==quit:  # this will break the loop if user type "quit" and stop the program 
        break                # break the loop 

    response=ollama.chat(
        model=pika,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user},
        ],
        options={"temperature": 0.0}, 
    )

    reply=(response.message.content)
    print(reply)

    for line in reply.splitlines():
        if "|" in line:
            parts = line.split("|")
            get_the_number = parts[1].strip()
            amount_number = int(float(get_the_number))
            Total += amount_number

    print("total =", Total)