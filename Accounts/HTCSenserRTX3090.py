import subprocess
import threading
import time

def show_nonblocking_popup_powershell(title, message, icon):
    """使用PowerShell显示弹出窗口，更好的中文支持"""
    # PowerShell命令
    ps_script = f'''
Add-Type -AssemblyName System.Windows.Forms
[System.Windows.Forms.MessageBox]::Show("{message}", "{title}", 
    [System.Windows.Forms.MessageBoxButtons]::OK, 
    [System.Windows.Forms.MessageBoxIcon]::{icon})
'''

    try:
        # 启动PowerShell进程
        process = subprocess.Popen([
            'powershell', '-Command', ps_script
        ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

        # 等待进程结束（在后台线程中）
        def wait_process():
            process.wait()

        threading.Thread(target=wait_process, daemon=True).start()

    except Exception as e:
        print(f"创建弹出窗口失败: {e}")


# 使用示例
name = 'HTCSenserRTX3090'
messages = [
    (name, "我再去拉几个人", "Information"),
    (name, "给我个管理", "Information"),
    (name, "你们这些群成员不是很守规矩啊，我帮你们处理处理", "Warning"),
    (name, "群主是不是该给我了", 'Warning'),
    (name, "这个群现在归我们废屋村管，知道了吗", "Error")
]

print('[INFO] 开始显示窗口')
for i, (title, msg, icon) in enumerate(messages):
    show_nonblocking_popup_powershell(title, msg, icon)
    time.sleep(1)
    print(f"[INFO] 已触发第 {i + 1} 个弹出窗口")

