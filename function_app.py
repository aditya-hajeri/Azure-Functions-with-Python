import azure.functions as func

app = func.FunctionApp()

@app.function_name(name="HttpTrigerExample")
@app.route(route="Hello")

def main(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse("Hello, Azure!", status_code=200 )