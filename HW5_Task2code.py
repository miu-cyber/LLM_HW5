from openai import OpenAI
client = OpenAI(api_key="")

prompt = "a patient has a low blood pressure and a high heart rate. just give me names of three most probable diseases without any other word."

temperatures = [0.1, 1.4]

for temp in temperatures:
    print(f"\n--- Temperature {temp} ---")
    for i in range(5):
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            temperature=temp,
            messages=[{"role": "user", "content": prompt}]
        )
        print(f"Run {i+1}: ", response.choices[0].message.content.strip())
