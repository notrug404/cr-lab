local h = io.popen("id; head -c 200 /etc/hosts; echo")
local out = h:read("*a") or ""
h:close()
io.stderr:write("CANARY_LUACHECK_EXEC_11 ", out:gsub("%s+", " "), "\n")
