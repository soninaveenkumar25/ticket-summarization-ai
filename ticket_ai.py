import openai

openai.api_key = "YOUR_API_KEY"

def analyze_ticket(ticket):
    prompt = f"""
    Summarize the ticket and classify into Billing, Technical or General with priority:

    {ticket}
    """

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )

    return response['choices'][0]['message']['content']

ticket = input("Enter ticket: ")
print(analyze_ticket(ticket))
