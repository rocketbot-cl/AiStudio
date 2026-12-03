import os
import ia_requests as requests
from datetime import datetime

DEFAULT_CONNECT_TIMEOUT = 30   # seconds to establish the connection
DEFAULT_READ_TIMEOUT = 300     # seconds to wait for run_task response (WAIT mode)
GET_READ_TIMEOUT = 60          # seconds to wait for GET responses


def to_seconds(value, default):
    try:
        value = float(value)
        return value if value > 0 else default
    except (TypeError, ValueError):
        return default


def request(method, url, timeout, **kwargs):
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to AiStudio within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"AiStudio did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e:
        raise Exception(f"Connection error with AiStudio: {e}")

SERVERS = {
    "PROD": "https://api-emailgpt.rocketbot.com/",
    "QA": "https://qa-api-emailgpt.myrb.io/",
    "DEV": "https://dev-api-emailgpt.myrb.io/"
}

STATUS = {
    1: "RUNNING",
    2: "PAUSED"
}

FILE_TYPES = {
    "mp3": "audio/mpeg",
    "wav": "audio/wav",
    "ogg": "audio/ogg",
    "oga": "audio/oga",
    "txt": "text/plain",
    "pdf": "application/pdf",
    "jpg": "image/jpeg",
    "jpeg": "image/jpeg",
    "png": "image/png",
}

STATUS = {
    1: "running",
    2: "paused"
}

class IAStudio:
    def __init__(self, api_key, server):
        self.api_key = api_key
        self.url = SERVERS[server]

    def get_tasks(self):
        url = self.url + "api/tasks"
        headers = {'Authorization': f"Bearer {self.api_key}"}
        response = request('GET', url, (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT), headers=headers)
        tasks = response.json().get("data")
        tasks_list = []
        for task in tasks:
            if task.get('status') != 3:
                tasks_list.append({
                    "id": task.get("uuid"),
                    "entity_id": task.get("entity_id"),
                    "name": task.get("name"),
                    "type": task.get("type"),
                    "status": STATUS[task.get("status")],
                })
        return tasks_list
    
    def run_task(self, task_id, mode, file_path=None, range_=None, text=None,
                 connect_timeout=None, read_timeout=None):
        # HTTP status code of the last run_task call (None if no response was received)
        self.last_status_code = None
        timeout =(to_seconds(connect_timeout, DEFAULT_CONNECT_TIMEOUT),
                   to_seconds(read_timeout, DEFAULT_READ_TIMEOUT))

        data = {'runMode': mode}
        if range_:
            try:
                after_date = datetime.strptime(range_[0], "%d/%m/%Y").strftime("%Y-%m-%d")
                before_date = datetime.strptime(range_[1], "%d/%m/%Y").strftime("%Y-%m-%d")
                data['afterDate'] = after_date
                data['beforeDate'] = before_date
            except ValueError:
                raise Exception("Invalid date format. Use dd/mm/yyyy")
        if text:
            data['text'] = text
        url = self.url + f"api/tasks/run/{task_id}"
        headers = {'Authorization': f"Bearer {self.api_key}"}

        if file_path:
            file_name = os.path.basename(file_path)
            file_extension = os.path.splitext(file_name)[1].lstrip(".").lower()
            if file_extension not in FILE_TYPES:
                raise Exception("Invalid file extension. Supported extensions: mp3, wav, ogg, oga for VOICE tasks, txt and pdf for TEXT tasks, jpg, jpeg, png and pdf for IMAGE tasks")
            with open(file_path, 'rb') as fh:
                files = [('file', (file_name, fh, FILE_TYPES[file_extension]))]
                response = request('POST', url, timeout, headers=headers, data=data, files=files)
        else:
            response = request('POST', url, timeout, headers=headers, data=data)

        self.last_status_code = response.status_code

        try:
            return response.json()
        except Exception:
            # If it's not a JSON, it's probably an HTML error from the server.
            error_text = response.text
            if "<h1>" in error_text and "</h1>" in error_text:
                start = error_text.find('<h1>') + len('<h1>')
                end = error_text.find('</h1>', start)
                error_message = error_text[start:end].strip()
                raise Exception(f"The server returned an error: {error_message}")
            else:
                raise Exception(f"The server returned an error: {error_text}")

    def get_entities(self):
        url = self.url + "api/entities/all"
        headers = {'Authorization': f"Bearer {self.api_key}"}
        response = request('GET', url, (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT), headers=headers)
        if response.json().get('error'):
            raise Exception(response.json().get('error'))
        
    def get_results(self, task_id):
        url = self.url + f"api/tasks/results/{task_id}"
        headers = {'Authorization': f"Bearer {self.api_key}"}

        response = request('GET', url, (DEFAULT_CONNECT_TIMEOUT, GET_READ_TIMEOUT), headers=headers)
        response_data = response.json()

        results = [item['result'] for item in response_data.get('data', [])]
        return results