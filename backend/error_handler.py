def handle_error(response, model_name):

    if response is None:
        return f"{model_name} failed to generate a response."

    if isinstance(response, str) and "Error:" in response:
        return response

    return response