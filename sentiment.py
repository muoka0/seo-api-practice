import requests

url = 'https://text-processing.com/api/sentiment/'

text = input('Enter text: ')

myobj = {'text': text}
response = requests.post(url, data=myobj)

print(response.json())