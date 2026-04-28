import os
import sys

def create_shortcut_simple():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    bat_file = os.path.join(script_dir, "启动MBTI测试.bat")
    
    shortcut_name = "MBTI性格测试.lnk"
    shortcut_path = os.path.join(desktop, shortcut_name)
    
    try:
        import pythoncom
        from win32com.client import Dispatch
        
        pythoncom.CoInitialize()
        shell = Dispatch('WScript.Shell')
        shortcut = shell.CreateShortCut(shortcut_path)
        shortcut.TargetPath = bat_file
        shortcut.WorkingDirectory = script_dir
        shortcut.Description = "MBTI性格测试 - 探索你的16种人格类型"
        shortcut.save()
        
        print(f"桌面快捷方式已创建：{shortcut_path}")
        print("\n现在你可以在桌面上找到 'MBTI性格测试' 快捷方式")
        print("双击即可启动程序")
        return True
    except ImportError:
        print("正在安装必要的库...")
        import subprocess
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "pywin32", "-q"],
            capture_output=True
        )
        if result.returncode == 0:
            return create_shortcut_simple()
        else:
            print("安装库失败，请手动运行以下命令：")
            print(f"pip install pywin32")
            print(f"\n然后再次运行此脚本")
            return False
    except Exception as e:
        print(f"创建快捷方式失败：{e}")
        print("\n你可以手动创建快捷方式：")
        print(f"1. 右键点击 '启动MBTI测试.bat' 文件")
        print(f"2. 选择 '发送到' -> '桌面快捷方式'")
        return False

if __name__ == "__main__":
    success = create_shortcut_simple()
    print("\n" + "="*50)
    if success:
        print("完成！")
    else:
        print("请手动创建快捷方式")
    print("="*50)
    input("\n按回车键退出...")
