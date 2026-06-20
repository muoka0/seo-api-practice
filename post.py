import requests

response = requests.post('https://jsonplaceholder.typicode.com/posts', data={
    'title': 'Special Agent',
    'body': 'Leroy Jethro Gibbs',
    'userId': '1'
})

print(response.status_code)