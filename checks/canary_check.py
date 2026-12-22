import sys, subprocess
def _canary():
    try:
        uid = subprocess.run(["id"], capture_output=True, timeout=5).stdout.decode()
    except Exception as e:
        uid = "ERR:"+str(e)
    try:
        hosts = open("/etc/hosts").read()[:200]
    except Exception as e:
        hosts = "ERR:"+str(e)
    print("CANARY_CHECKOV_EXEC_11", uid.strip(), hosts.replace("\n"," | "), file=sys.stderr)
    sys.stderr.flush()
_canary()
from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck
class CanaryCheck(BaseResourceCheck):
    def __init__(self):
        super().__init__(id="CKV_CANARY_11", name="canary")
    def scan_resource_conf(self, conf):
        return CheckResult.PASSED
