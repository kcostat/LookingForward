#!/usr/bin/env python3
"""
Script para processar as pastas LIRA MOVE automaticamente no ComfyUI
Usa AnimateDiff local - sem APIs pagas
"""

import os, json, shutil, requests, time, glob

COMFYUI_URL = "http://127.0.0.1:8188"
LIRA_BASE   = os.path.expanduser("~/Desktop/Lira Fotos")
OUTPUT_DIR  = os.path.expanduser("~/Desktop/Lira Output")
COMFYUI_INPUT  = os.path.expanduser("~/ComfyUI/input")
COMFYUI_OUTPUT = os.path.expanduser("~/ComfyUI/output")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(COMFYUI_INPUT, exist_ok=True)

def check_comfyui():
    try:
        r = requests.get(f"{COMFYUI_URL}/system_stats", timeout=5)
        return r.status_code == 200
    except:
        return False

def upload_image(img_path):
    filename = os.path.basename(img_path)
    dest = os.path.join(COMFYUI_INPUT, filename)
    shutil.copy2(img_path, dest)
    # Upload via API
    with open(img_path, 'rb') as f:
        r = requests.post(f"{COMFYUI_URL}/upload/image",
                         files={"image": (filename, f, "image/jpeg")},
                         data={"overwrite": "true"})
    return filename

def build_workflow(image_filename, output_name):
    """Workflow AnimateDiff 100% local - sem APIs externas"""
    return {
        "1": {
            "class_type": "CheckpointLoaderSimple",
            "inputs": {"ckpt_name": "sd15.safetensors"}
        },
        "2": {
            "class_type": "CLIPTextEncode",
            "inputs": {
                "clip": ["1", 1],
                "text": "beautiful woman, cinematic, smooth motion, high quality, 8k, photorealistic, detailed"
            }
        },
        "3": {
            "class_type": "CLIPTextEncode",
            "inputs": {
                "clip": ["1", 1],
                "text": "ugly, blurry, distorted, watermark, text, deformed, bad anatomy"
            }
        },
        "4": {
            "class_type": "LoadImage",
            "inputs": {"image": image_filename}
        },
        "5": {
            "class_type": "ImageScale",
            "inputs": {
                "image": ["4", 0],
                "upscale_method": "lanczos",
                "width": 512,
                "height": 768,
                "crop": "center"
            }
        },
        "6": {
            "class_type": "VAEEncode",
            "inputs": {
                "pixels": ["5", 0],
                "vae": ["1", 2]
            }
        },
        "7": {
            "class_type": "ADE_AnimateDiffLoaderWithContext",
            "inputs": {
                "model": ["1", 0],
                "model_name": "mm_sd_v15_v2.ckpt",
                "beta_schedule": "sqrt_linear (AnimateDiff)",
                "motion_scale": 1.0,
                "apply_v2_models_properly": True
            }
        },
        "8": {
            "class_type": "ADE_EmptyLatentImageLarge",
            "inputs": {
                "width": 512,
                "height": 768,
                "batch_size": 16
            }
        },
        "9": {
            "class_type": "KSampler",
            "inputs": {
                "model": ["7", 0],
                "positive": ["2", 0],
                "negative": ["3", 0],
                "latent_image": ["8", 0],
                "seed": 42,
                "steps": 20,
                "cfg": 7.0,
                "sampler_name": "euler",
                "scheduler": "karras",
                "denoise": 0.7
            }
        },
        "10": {
            "class_type": "VAEDecode",
            "inputs": {
                "samples": ["9", 0],
                "vae": ["1", 2]
            }
        },
        "11": {
            "class_type": "SaveAnimatedWEBP",
            "inputs": {
                "images": ["10", 0],
                "filename_prefix": output_name,
                "fps": 8,
                "lossless": False,
                "quality": 90,
                "method": "default"
            }
        }
    }

def queue_prompt(workflow):
    r = requests.post(f"{COMFYUI_URL}/prompt",
                      json={"prompt": workflow},
                      headers={"Content-Type": "application/json"})
    return r.json()

def wait_for_completion(prompt_id, timeout=600):
    start = time.time()
    while time.time() - start < timeout:
        r = requests.get(f"{COMFYUI_URL}/history/{prompt_id}")
        data = r.json()
        if prompt_id in data:
            status = data[prompt_id].get("status", {})
            if status.get("completed"):
                return data[prompt_id]
            if status.get("status_str") == "error":
                return None
        time.sleep(3)
    return None

def find_photo(folder):
    for ext in ['*.jpg','*.jpeg','*.png','*.JPG','*.JPEG','*.PNG']:
        files = glob.glob(os.path.join(folder, ext))
        if files:
            return files[0]
    return None

def find_video(folder):
    for ext in ['*.mp4','*.MP4','*.mov','*.MOV']:
        files = glob.glob(os.path.join(folder, ext))
        if files:
            return files[0]
    return None

def main():
    print("=" * 50)
    print("LIRA FOTOS - AnimateDiff Local")
    print("=" * 50)

    if not check_comfyui():
        print("❌ ComfyUI não está rodando!")
        print("   cd ~/ComfyUI && /opt/homebrew/bin/python3.11 main.py --force-fp16")
        return

    print("✅ ComfyUI conectado!\n")

    folders = sorted(glob.glob(os.path.join(LIRA_BASE, "LIRA MOVE *")))
    print(f"📁 {len(folders)} pastas encontradas\n")

    for i, folder in enumerate(folders):
        name = os.path.basename(folder)
        photo = find_photo(folder)
        video = find_video(folder)

        print(f"[{i+1}/{len(folders)}] {name}")

        if not photo:
            print(f"  ⚠️  Sem foto — pulando\n")
            continue
        if not video:
            print(f"  ⚠️  Sem vídeo — pulando\n")
            continue

        print(f"  📸 {os.path.basename(photo)}")
        print(f"  🎬 {os.path.basename(video)}")

        # Upload foto
        img_filename = upload_image(photo)
        output_name  = f"lira_move_{i+1:02d}"

        # Envia workflow
        workflow = build_workflow(img_filename, output_name)
        result   = queue_prompt(workflow)

        if "prompt_id" not in result:
            print(f"  ❌ Erro: {result}\n")
            continue

        prompt_id = result["prompt_id"]
        print(f"  ⏳ Gerando... (pode demorar 2-5 min)")

        history = wait_for_completion(prompt_id)
        if history:
            print(f"  ✅ Concluído!")
            # Copia para output
            for f in glob.glob(os.path.join(COMFYUI_OUTPUT, f"{output_name}*")):
                dest = os.path.join(OUTPUT_DIR, os.path.basename(f))
                shutil.copy2(f, dest)
                print(f"  💾 {os.path.basename(dest)}")
        else:
            print(f"  ❌ Falhou ou timeout")
        print()

    print("=" * 50)
    print(f"✅ Concluído! Resultados em:")
    print(f"   {OUTPUT_DIR}")
    print("=" * 50)

    # Notificação Mac
    os.system('osascript -e \'display notification "Vídeos da Lira prontos em ~/Desktop/Lira Output" with title "ComfyUI" sound name "Glass"\'')

if __name__ == "__main__":
    main()
