import requests
from config import API_BASE_URL

def get(url):
    return requests.get(API_BASE_URL + url)

def post(url, json):
    return requests.post(API_BASE_URL + url, json=json)

def put(url, json):
    return requests.put(API_BASE_URL + url, json=json)

def delete(url):
    return requests.delete(API_BASE_URL + url)