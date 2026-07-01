import hashlib, hmac, json, requests

secret = ""
endpoint = "https://howgood-apply-api.howgood.workers.dev/apply"

payload = {
    "name": "Joanna Bate",
    "email": "joannabate85@gmail.com",
    "resume": "https://docs.google.com/document/d/1A1Ez7FcphsBXvNAHoqP4FjDlU6kIxmVXj_8NGhTJnaY/edit?usp=sharing",       # URL to your resume
    "location": "San Francisco, CA",     # e.g. "New York, NY"
    "linkedin": "https://www.linkedin.com/in/joannabate/",
    "codeLink": "https://github.com/joannabate/howgood/",     # URL to the repo/gist containing THIS script
    "yearsPython": 12,
    "yearsDjango": 1,
}

body = json.dumps(payload)
signature = hmac.new(secret.encode(), body.encode(), hashlib.sha256).hexdigest()

resp = requests.post(
    endpoint,
    data=body,
    headers={
        "Content-Type": "application/json",
        "X-HMAC-Signature": signature,
    },
)
print(resp.status_code, resp.json())