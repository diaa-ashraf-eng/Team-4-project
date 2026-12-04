import json


def lambda_handler(event, context):
    """Backend of the REST API 'mostafa-secure-api' (GET /hello, Lambda proxy integration).

    Returns the response shown in Figure 6.1 of the report.
    """
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps({"message": "Hello from the secure API", "owner": "mostafa"}),
    }
