import ctypes
from ctypes import wintypes
import os

advapi32 = ctypes.windll.advapi32
kernel32 = ctypes.windll.kernel32

TOKEN_QUERY = 0x0008
TokenIntegrityLevel = 25

class SID_AND_ATTRIBUTES(ctypes.Structure):
    _fields_ = [("Sid", ctypes.c_void_p),
                ("Attributes", wintypes.DWORD)]

class TOKEN_MANDATORY_LABEL(ctypes.Structure):
    _fields_ = [("Label", SID_AND_ATTRIBUTES)]

def get_process_integrity(pid):
    hProc = kernel32.OpenProcess(0x1000, False, pid) # PROCESS_QUERY_LIMITED_INFORMATION
    if not hProc:
        return f"Could not open process: {kernel32.GetLastError()}"
    hToken = wintypes.HANDLE()
    if not advapi32.OpenProcessToken(hProc, TOKEN_QUERY, ctypes.byref(hToken)):
        kernel32.CloseHandle(hProc)
        return f"Could not open token: {kernel32.GetLastError()}"
    
    dwLen = wintypes.DWORD()
    advapi32.GetTokenInformation(hToken, TokenIntegrityLevel, None, 0, ctypes.byref(dwLen))
    buf = (ctypes.c_byte * dwLen.value)()
    if advapi32.GetTokenInformation(hToken, TokenIntegrityLevel, ctypes.byref(buf), dwLen.value, ctypes.byref(dwLen)):
        pLabel = ctypes.cast(buf, ctypes.POINTER(TOKEN_MANDATORY_LABEL))
        pSubAuth = advapi32.GetSidSubAuthority(pLabel.contents.Label.Sid, 0)
        subAuth = ctypes.cast(pSubAuth, ctypes.POINTER(wintypes.DWORD)).contents.value
        advapi32.CloseHandle(hToken)
        kernel32.CloseHandle(hProc)
        levels = {
            0x1000: "Low",
            0x2000: "Medium",
            0x3000: "High (Administrator)",
            0x4000: "System"
        }
        return f"{levels.get(subAuth, f'0x{subAuth:04x}')} (0x{subAuth:x})"
    advapi32.CloseHandle(hToken)
    kernel32.CloseHandle(hProc)
    return "Error getting token info"

print("Current Python Integrity:", get_process_integrity(os.getpid()))
print("Opera (PID 22336) Integrity:", get_process_integrity(22336))
