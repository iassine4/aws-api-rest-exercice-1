import json

data = {
    "items": [
        {"id": 1, "name": "Item 1", "price": 10.99},
        {"id": 2, "name": "Item 2", "price": 15.99},
        {"id": 3, "name": "Item 3", "price": 20.99}
    ]
}

def lambda_handler(event, context):
    http_method = event["httpMethod"]

    if http_method == "GET":
        response = {
            "statusCode": 200,
            "body": json.dumps(data)
        }
        return response

    elif http_method == "POST":
        body = json.loads(event["body"])
        data["items"].append(body)

        response = {
            "statusCode": 200,
            "body": json.dumps(data)
        }
        return response

    elif http_method == "PUT":
        body = json.loads(event["body"])

        for item in data["items"]:
            if item["id"] == body["id"]:
                item.update(body)
                break

        response = {
            "statusCode": 200,
            "body": json.dumps(data)
        }
        return response