import sys
import zipfile
import os
import subprocess


def extract_zip(filepath, extract_to=None, password=None):
    #zip_ref = zipfile.ZipFile(filepath, 'r')
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"ZIP文件不存在: {filepath}")
    if extract_to is None:
        basename = os.path.splitext(filepath)[0]
        extract_to = basename
    os.makedirs(extract_to, exist_ok=True)
    try:
        with zipfile.ZipFile(filepath) as zf:
            if password:
                zf.setpassword(password)
            zf.extractall(extract_to)
        print(f"陈功解压账号到:{extract_to}")
        return True
    except Exception as e:
        if "encrypted" in str(e):
            raise RuntimeError("ZIP已加密，需要密码")
        else:
            raise RuntimeError(f"解压失败：{e}")

def run_command(command):
    command = ['python',"./GeiGai-Bodhi.py"]
    subprocess.run(command, shell=True, check=True)

if __name__ == "__main__":
    pass