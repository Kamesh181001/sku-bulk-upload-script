import requests
import os


def run_query(query, variables={}):
    print(query)
    body = {'query': query, 'variables': variables}
    response = _make_post_call(body)
    print(response)
    if response.get('data') is not None:
        return response.get('data')
    raise RuntimeError('query failed: ' + str(response))


def _make_post_call(body):


    url = os.getenv("HASURA_GRAPHQL_ENDPOINT")
    secret = os.getenv("HASURA_GRAPHQL_ENDPOINT")

    headers = {
        'Content-type': 'application/json',
        'x-hasura-admin-secret': secret
    }
    response = requests.post(url, json=body, headers=headers, timeout=10)
    return response.json()
