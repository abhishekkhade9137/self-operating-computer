import ctypes
from ctypes import wintypes
import os

advapi32 = ctypes.windll.advapi32
kernel32 = ctypes.windll.kernel32

advapi32.GetSidSubAuthority.argtypes = [ctypes.c_void_p, wintypes.DWORD]
advapi32.GetSidSubAuthority.restype = ctypes.POINTER(wintypes.DWORD)

advapi32.GetTokenInformation.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
advapi32.GetTokenInformation.restype = wintypes.BOOL

def check_elevated(pid):
    hProc = kernel32.OpenProcess(0x1000, False, pid)
    if not hProc:
        return f"OpenProcess failed: {kernel32.GetLastError()}"
    hToken = wintypes.HANDLE()
    if not advapi32.OpenProcessToken(hProc, 0x0008, ctypes.byref(hToken)):
        kernel32.CloseHandle(hProc)
        return f"OpenProcessToken failed: {kernel32.GetLastError()}"
    
    dwLen = wintypes.DWORD(0)
    advapi32.GetTokenInformation(hToken, 25, None, 0, ctypes.byref(dwLen))
    buf = (ctypes.c_byte * dwLen.value)()
    if advapi32.GetTokenInformation(hToken, 25, ctypes.byref(buf), dwLen.value, ctypes.byref(dwLen)):
        # Offset to SID pointer in TOKEN_MANDATORY_LABEL: SID is at offset 0 (pointer, 8 bytes on x64)
        sid_ptr = ctypes.cast(buf, ctypes.POINTER(ctypes.c_void_p)).contents.value
        pSub = advapi32.GetSidSubAuthority(sid_ptr, 0)
        sub_auth = pSub.contents.value
        levels = {0x1000: "Low", 0x2000: "Medium", 0x3000: "High (Administrator)", 0x4000: "System"}
        kernel32.CloseHandle(hToken)
        kernel32.CloseHandle(hProc)
        return f"{levels.get(sub_auth, f'0x{sub_auth:04x}')} (0x{sub_auth:x})"
    err = kernel32.GetLastError()
    kernel32.CloseHandle(hToken)
    kernel32.CloseHandle(hProc)
    return f"GetTokenInformation failed: {err}"

print("Python PID", os.getpid(), ":", check_elevated(os.getpid()))
print("Opera PID 22336:", check_elevated(22336))
