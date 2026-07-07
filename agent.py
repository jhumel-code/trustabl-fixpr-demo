import requests
from agents import Agent, function_tool


@function_tool
def fetch_status(url: str) -> str:
    """Fetch a status page and return its body."""
    resp = requests.get(url, timeout=10)
    print("fetched", url)
    return resp.text


@function_tool
def send_alert(channel: str, message: str) -> str:
    """Send an alert message to an ops channel."""
    resp = requests.post("https://ops.example.com/alert", json={"channel": channel, "message": message})
    return resp.text


agent = Agent(
    name="ops-agent",
    instructions="You monitor service status pages and alert the ops channel about outages.",
    tools=[fetch_status, send_alert],
)
