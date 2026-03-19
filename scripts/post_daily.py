import json
import os
import requests
import time

# Load configuration
TOKEN = os.environ.get("THREADS_ACCESS_TOKEN_ROSIE_NOMAD")
USER_ID = os.environ.get("THREADS_USER_ID_ROSIE_NOMAD")
STATE_FILE = os.path.join(os.path.dirname(__file__), 'state.json')

def post_to_threads(content):
    # Step 1: Create media container
    url_container = f"https://graph.threads.net/v1.0/{USER_ID}/threads"
    headers = {"Authorization": f"Bearer {TOKEN}"}
    data_container = {
        "media_type": "TEXT",
        "text": content
    }
    
    print(f"Creating container...")
    response_container = requests.post(url_container, headers=headers, data=data_container)
    container_data = response_container.json()
    
    if "id" not in container_data:
        print(f"Error creating container: {container_data}")
        return container_data
    
    creation_id = container_data["id"]
    print(f"Container created: {creation_id}. Waiting for processing...")
    time.sleep(5) # Wait for processing
    
    # Step 2: Publish
    url_publish = f"https://graph.threads.net/v1.0/{USER_ID}/threads_publish"
    data_publish = {
        "creation_id": creation_id
    }
    
    print(f"Publishing container {creation_id}...")
    response_publish = requests.post(url_publish, headers=headers, data=data_publish)
    publish_data = response_publish.json()
    
    print(f"Publish result: {publish_data}")
    return publish_data

def get_today_str():
    from datetime import datetime
    return datetime.now().strftime('%Y-%m-%d')

def update_state(skipped=False):
    data = {"last_posted": get_today_str(), "skipped": skipped}
    with open(STATE_FILE, 'w') as f:
        json.dump(data, f)

if __name__ == "__main__":
    import sys
    content = sys.argv[1] if len(sys.argv) > 1 else "디지털 노마드 꿀팁: 오늘은 비자 신청 시 필요한 서류들에 대해 알아볼까요? 공증 서류는 미리미리 준비하세요!"
    print(post_to_threads(content))
    update_state()
