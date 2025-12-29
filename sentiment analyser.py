import requests

#hugging face API URL for sentiment analysis
api_url = "https://api-inference.huggingface.co/models/distilbert/distilbert-base-uncased-finetuned-sst-2-english"

api_key = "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"

#replaced with your hugging face API token
headers = {
    "Authorization": f"Bearer {api_key}"}

#Sample text for sentiment analysis
text = "I love this movie! It was fantastic."

#Send POST request to the hugging face API
response = requests.post(api_url, headers=headers, json={"inputs": text})

if response.status_code == 200:
    #parse the response JSON
    result = response.json()
    print(f"Sentiment: {result[0]['label']} with confidence score: {result[0]['score']}")
else:
    print(f"Error: {response.status_code}")
