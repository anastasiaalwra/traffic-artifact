import os
import json


# Set TLS key log file **before anything else**
# tls_keyfile = r"tls_keys\gemini\gemini-2.5-flash\gemini-2.5-flash.key"
# os.makedirs(os.path.dirname(tls_keyfile), exist_ok=True)
# os.environ["SSLKEYLOGFILE"] = tls_keyfile
# print(f"TLS keys will be logged to: {tls_keyfile}")

import requests
import logging
import sys
import time
from datetime import timedelta
from google import genai
import utility_functions as ut
import argparse
import models

parser = argparse.ArgumentParser()
parser.add_argument("-np", "--numberOfPrompts", help="number of max prompts to send", type=int, default=100)
args = parser.parse_args()

WIFI_INT="[wifi interface name]"


start_time = time.time()

logging.basicConfig(stream=sys.stdout, level=logging.INFO)
logger = logging.getLogger(__name__)


# ----------------------------
# LLM Prompt Functions
# ----------------------------
def send_prompt_to_local_slm(prompt, model, tls_keyfile=None):
    payload = {"model": model, "prompt": prompt, "stream": True}

    try:
        full_text = ""

        with requests.post(
            "http://localhost:11434/api/generate",
            json=payload,
            stream=True,
        ) as response:

            for line in response.iter_lines(decode_unicode=True):
                if not line:
                    continue

                chunk = json.loads(line)

                if "response" in chunk:
                    full_text += chunk["response"]

              
                if chunk.get("done", False):
                    break

        return full_text

    except requests.RequestException as e:
        logger.error(f"Error querying local LLM: {e}")
        return None

def send_prompt_to_gemini_agent(prompt, model="models/gemini-2.5-flash", tls_keyfile=None):
    """Send prompt to Gemini while capturing TLS session keys."""

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY environment variable is not set")

    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(model=model, contents=prompt)

    logger.info(f"Prompt sent to Gemini: {prompt}")
    logger.info(f"Response: {response.text}")

    return response.text


# ----------------------------
# Capture Traffic
# ----------------------------
def capture_llm_network_traffic_with_tshark(path, interface, model, func, num_of_prompts,prompt_index, tls_keyfile=None):
    logger.info("Starting tshark")
    tshark_process = ut.run_tshark(interface, path)

    from utility_functions import extract_responses_from_jsonl
    #https://www.kaggle.com/datasets/anthonytherrien/ai-generated-prompts-dataset?select=data.jsonl
    prompts = extract_responses_from_jsonl("prompts.jsonl")

    try:
        last_response = None

        for i in range(num_of_prompts):
            logger.info(f"Sending prompt {prompt_index+1} out of {num_of_prompts}: {prompts[prompt_index]}")
            last_response = func(prompts[prompt_index], model, tls_keyfile=tls_keyfile)
            prompt_index+=1

        logger.info("All prompts completed. Waiting for TCP/TLS close...")
        time.sleep(3)  # allow FIN + TLS close_notify packets

        if last_response:
            logger.info(f"Last response: {last_response[:200]}")

    except Exception as e:
        logger.error(f"Error during LLM request: {e}")

    finally:
        logger.info("Stopping tshark")
        ut.kill_tshark(tshark_process)



def llm_traffic(agent_name,nprompts):
    if agent_name == "gemini":
        model = "models/gemini-2.5-flash"
        model_name = "gemini-2.5-flash"

        pcap_dir = f"pcaps/llms/{agent_name}/{model_name}"
        tls_dir = f"tls_keys/{agent_name}/{model_name}"
        decrypted_pcaps=f"decrypted_pcaps/{agent_name}/{model_name}"
        
        os.makedirs(pcap_dir, exist_ok=True)
        os.makedirs(tls_dir, exist_ok=True)
        os.makedirs(decrypted_pcaps, exist_ok=True)


        path = f"{pcap_dir}/{model_name}_llm_capture_prompts_num_{nprompts}.pcap"
        #tls_keyfile = f"{tls_dir}/{model_name}.key"
        decrypted_file  = os.path.join(decrypted_pcaps, f"{model_name}_llm_capture.pcap")
        with open(decrypted_file, "w") as file:
            pass  # 'pass' does nothing, leaving the file empty
        interface_name=interface_name = WIFI_INT
        capture_llm_network_traffic_with_tshark(path, interface_name, model, send_prompt_to_gemini_agent,nprompts, tls_keyfile=None)

def slm_traffic(model,nprompts,npcaps_per_model,prompt_index=0):
    model_name=model.replace(":", "_")
    pcap_dir = f"pcaps/slms/{model_name}"
    os.makedirs(pcap_dir, exist_ok=True)
    j=1
    for i in range(npcaps_per_model):#csvs
        path = f"{pcap_dir}/{model_name}_slm_capture_prompts_num_{j}_n{i+1}.pcap"
        interface_name=interface_name = "lo"
        capture_llm_network_traffic_with_tshark(path, interface_name, model, send_prompt_to_local_slm,j,prompt_index, tls_keyfile=None)
        prompt_index+=j
        j+=1
        

# ----------------------------
# Main
# ----------------------------
if __name__ == "__main__":
    nprompts=args.numberOfPrompts
    npcaps_per_model=nprompts
    
    #llm_traffic("gemini",nprompts)

    models=models.slm_models
    for model in models:
        prompt_index=0
        slm_traffic(model,nprompts,npcaps_per_model,prompt_index)

    elapsed_seconds = time.time() - start_time
    elapsed = timedelta(seconds=int(elapsed_seconds))
    print(f"Elapsed time: {elapsed}")
   
    #ut.list_tshark_interfaces()

