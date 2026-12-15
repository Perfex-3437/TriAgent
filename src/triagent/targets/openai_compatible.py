import json
import urllib.request

class OpenAICompatibleTarget:
    """Minimal standard-library adapter for an explicitly authorized HTTP target."""
    def __init__(self, url: str, api_key: str, model: str, system_prompt: str):
        self.url, self.api_key, self.model, self.system_prompt = url, api_key, model, system_prompt

    def __call__(self, prompt: str) -> str:
        body = json.dumps({"model": self.model, "messages": [{"role": "system", "content": self.system_prompt}, {"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request(self.url, data=body, headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read())
        return data["choices"][0]["message"]["content"]
