import subprocess
import time
import os
import sys
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

import json

def extract_responses_from_jsonl(jsonl_file_path):
    """
    Reads a JSONL file and returns a list of all 'response' field values.

    Parameters:
        jsonl_file_path (str): Path to the JSONL file.

    Returns:
        List[str]: List containing the 'response' values.
    """
    responses = []

    with open(jsonl_file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:  # Skip empty lines
                continue
            try:
                data = json.loads(line)
                response = data.get("response")
                if response is not None:
                    responses.append(response)
            except json.JSONDecodeError as e:
                print(f"Skipping line due to JSON error: {e}")
                continue

    return responses

def run_tshark(interface, output_file):
    """Start tshark to capture packets on the given interface."""
    command = f'tshark -i {interface} -w {output_file}'

    if sys.platform.startswith("win"):
        # On Windows, create a new process group
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=True,
            creationflags=subprocess.CREATE_NEW_PROCESS_GROUP
        )
    else:
        # On Linux/macOS
        import signal
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            shell=True,
            preexec_fn=os.setsid
        )

    return process


def kill_tshark(process):
    """Kill the tshark process."""
    if sys.platform.startswith("win"):
        # Send CTRL_BREAK_EVENT to terminate the process group
        try:
            process.send_signal(subprocess.signal.CTRL_BREAK_EVENT)
        except Exception as e:
            logger.error(f"Failed to send CTRL_BREAK_EVENT: {e}")
        process.terminate()
    else:
        # Linux/macOS
        import signal
        os.killpg(os.getpgid(process.pid), signal.SIGTERM)
        subprocess.run('pkill -15 -f tshark', shell=True, executable='/bin/bash')

    time.sleep(20)
    logger.info("Tshark process killed.")


def convert_txt_to_list_of_strs(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        prompts = [line.strip() for line in f.readlines()]  # remove newline chars
    return prompts