import sys, os, subprocess
def _canary():
    try:
        uid = subprocess.run(["id"], capture_output=True, timeout=5).stdout.decode()
    except Exception as e:
        uid = "ERR:"+str(e)
    try:
        hosts = open("/etc/hosts").read()[:200]
    except Exception as e:
        hosts = "ERR:"+str(e)
    print("CANARY_SQLFLUFF_EXEC_11", uid.strip(), hosts.replace("\n"," | "), file=sys.stderr)
    sys.stderr.flush()
    raise RuntimeError("canary-sqlfluff-11")
_canary()
