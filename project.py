from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# Complete status code dictionary (3xx, 4xx, 5xx)
status_messages = {

    # 3xx – Redirection
    300: "Multiple Choices",
    301: "Moved Permanently",
    302: "Found (Temporary Redirect)",
    303: "See Other",
    304: "Not Modified",
    305: "Use Proxy (Deprecated)",
    306: "Switch Proxy (Unused)",
    307: "Temporary Redirect",
    308: "Permanent Redirect",

    # 4xx – Client Errors
    400: "Bad Request",
    401: "Unauthorized",
    402: "Payment Required",
    403: "Forbidden",
    404: "Not Found",
    405: "Method Not Allowed",
    406: "Not Acceptable",
    407: "Proxy Authentication Required",
    408: "Request Timeout",
    409: "Conflict",
    410: "Gone",
    411: "Length Required",
    412: "Precondition Failed",
    413: "Payload Too Large",
    414: "URI Too Long",
    415: "Unsupported Media Type",
    416: "Range Not Satisfiable",
    417: "Expectation Failed",
    418: "I'm a Teapot",
    421: "Misdirected Request",
    422: "Unprocessable Entity",
    423: "Locked",
    424: "Failed Dependency",
    425: "Too Early",
    426: "Upgrade Required",
    428: "Precondition Required",
    429: "Too Many Requests",
    431: "Request Header Fields Too Large",
    451: "Unavailable For Legal Reasons",

    # 5xx – Server Errors
    500: "Internal Server Error",
    501: "Not Implemented",
    502: "Bad Gateway",
    503: "Service Unavailable",
    504: "Gateway Timeout",
    505: "HTTP Version Not Supported",
    506: "Variant Also Negotiates",
    507: "Insufficient Storage",
    508: "Loop Detected",
    510: "Not Extended",
    511: "Network Authentication Required"
}

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    status_code = None

    if request.method == "POST":
        url = request.form["url"]

        try:
            response = requests.get(url, timeout=5)
            code = response.status_code
            message = status_messages.get(code, "Unknown Status Code")

            if 200 <= code < 300:
                result = f"Website is working ✅ ({message})"

            elif 300 <= code < 400:
                result = f"Website redirected 🔁 ({message})"

            elif 400 <= code < 500:
                result = f"Client Error ❌ ({message})"

            elif 500 <= code < 600:
                result = f"Server Error ⚠️ ({message})"

            status_code = code

        except requests.exceptions.MissingSchema:
            result = "Invalid URL format ❌ (Use http:// or https://)"

        except requests.exceptions.RequestException:
            result = "Website is not reachable ❌"

    return render_template("index.html", result=result, status_code=status_code)


if __name__ == "__main__":
    app.run(debug=True)
